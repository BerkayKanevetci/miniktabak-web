// Seminer sayfası: annebek.app/seminer.html?e=<etkinlik> (Berkay 09.12.2026)
// - Ayrıntılar herkese açık (expert_events_list p_id).
// - Ücretli seminer: web satışı açıksa (web_ticket_open, app_flags tami_seminer) web'e özel %10 indirimli bilet, kartla (Tami ortak ödeme sayfası),
//   tek çekim (odeme fonksiyonu 'seminer_baslat'). Kapalıyken "Annebek uygulamasında bilet al".
// - Bilet aynı Annebek hesabına yazılır (supabase/web-bilet.sql): uygulama "Katıl" gösterir, tekrar ödeme istemez.
// - Giriş: e-posta kodu; hesabı olmayan için hesap burada açılır (21.12.2026: Tami incelemesi, üye olmayan da ödeme sayfasına ulaşabilmeli).
(function () {
  var A = window.ANNEBEK || {}, U = window.AnnebekUzman, esc = U.esc;
  var q = new URLSearchParams(location.search);
  var id = /^[0-9a-f-]{36}$/i.test(q.get('e') || '') ? q.get('e') : null;
  var odeme = q.get('odeme');
  var $ = function (i) { return document.getElementById(i); };
  var box = $('sem'), tz = { timeZone: 'Europe/Istanbul' };
  var SK = 'annebek-web-oturum';
  var HK = A.url ? 'sb-' + A.url.split('//')[1].split('.')[0] + '-auth-token' : '';
  var ev = null, acik = false, uzman = null, bekleyen = null;
  // Sepet: ?e= ile gelinirse seminer sepete eklenir; adres sepet.html olarak kalır, sayfa yenilense de sepet tarayıcıda durur.
  var SP = window.SEPET && window.AnnebekSepet, degisti = null;
  if (SP) {
    if (id) { degisti = SP.ekle(id); try { history.replaceState(null, '', 'sepet.html'); } catch (x) {} }
    else id = SP.liste()[0] || null;
  }
  var BL = !!window.BILETLER; // Biletlerim sayfası

  function hata(t) { box.innerHTML = '<div class="semload">' + t + '<br><br><a href="uzman-seminerleri.html">Tüm seminerler</a></div>'; }
  if (!id && !SP && !BL) return hata('Seminer bulunamadı.');
  if (!A.url || !A.key) return hata('Seminer bilgisi şu an yüklenemedi.');

  function hdr(tok) { return { apikey: A.key, Authorization: 'Bearer ' + (tok || A.key), 'Content-Type': 'application/json' }; }
  function rpc(n, b, tok) {
    return fetch(A.url + '/rest/v1/rpc/' + n, { method: 'POST', headers: hdr(tok), body: JSON.stringify(b || {}) })
      .then(function (r) { if (!r.ok) throw r.status; return r.json(); });
  }
  function auth(path, b) {
    return fetch(A.url + '/auth/v1/' + path, { method: 'POST', headers: { apikey: A.key, 'Content-Type': 'application/json' }, body: JSON.stringify(b) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) { j.status = r.status; throw j; } return j; }); });
  }

  // ---------- Oturum (bu sayfanın kendi kaydı; yoksa annebek.app/hesap oturumu) ----------
  function oku() {
    try { var s = JSON.parse(localStorage.getItem(SK) || 'null'); if (s && s.access_token) return s; } catch (x) {}
    try {
      var h = JSON.parse(localStorage.getItem(HK) || 'null');
      if (h && h.access_token) return { access_token: h.access_token, refresh_token: h.refresh_token, expires_at: h.expires_at, email: h.user && h.user.email };
    } catch (x) {}
    return null;
  }
  function yaz(j) {
    var s = { access_token: j.access_token, refresh_token: j.refresh_token, expires_at: j.expires_at || Math.floor(Date.now() / 1000) + (j.expires_in || 3600), email: j.user && j.user.email };
    try { localStorage.setItem(SK, JSON.stringify(s)); } catch (x) {}
    return s;
  }
  function cikis() { try { localStorage.removeItem(SK); } catch (x) {} }
  function oturum() {
    var s = oku();
    if (!s) return Promise.resolve(null);
    if (s.expires_at && s.expires_at * 1000 > Date.now() + 60000) return Promise.resolve(s);
    if (!s.refresh_token) { cikis(); return Promise.resolve(null); }
    return auth('token?grant_type=refresh_token', { refresh_token: s.refresh_token }).then(yaz).catch(function () { cikis(); return null; });
  }

  // ---------- Biçimler ----------
  var anneFiyati = function (u) { return u > 0 ? (Math.ceil(Math.round(u * 110) / 100) * 100 - 1) / 100 : 0; }; // uygulamadaki fiyat
  var indirim = 10; // web'e özel: herkese %10, Premium üyeye %15 (sunucu web_ticket_price_for ile aynı; oturumda my_web_discount)
  var webFiyati = function (u) { return Math.round(anneFiyati(u) * (100 - indirim)) / 100; };
  var indAd = function () { return indirim === 15 ? 'Premium\'a özel %15 indirim' : 'Web\'e özel %10 indirim'; };
  var tl = function (n) { return n.toLocaleString('tr-TR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' TL'; };
  var ac = function () { return 'ac.html?e=' + encodeURIComponent(id) + '&t=' + encodeURIComponent(ev.title || ''); };

  function yukle() {
    if (BL) return biletlerYukle();
    if (SP && !id) { bosSepet(); return Promise.resolve(); }
    return oturum().then(function (s) {
      var liste = rpc('expert_events_list', { p_id: id }, s && s.access_token).catch(function (st) {
        if (s && st === 401) { cikis(); return rpc('expert_events_list', { p_id: id }); }
        throw st;
      });
      return Promise.all([liste, rpc('web_ticket_open').catch(function () { return false; }), rpc('web_experts').catch(function () { return []; }), s,
        s ? rpc('my_web_discount', {}, s.access_token).catch(function () { return 10; }) : 10]);
    }).then(function (r) {
      ev = (r[0] || [])[0] || null;
      acik = r[1] === true;
      indirim = r[4] === 15 ? 15 : 10;
      uzman = ev ? (r[2] || []).filter(function (x) { return x.id === ev.expert_id; })[0] || null : null;
      if (!ev) { if (SP) { SP.sil(id); id = null; return bosSepet('Sepetinizdeki seminer sona erdiği için sepetten çıkarıldı.'); } return hata('Bu seminer bulunamadı ya da sona erdi.'); }
      ciz(r[3]);
    }).catch(function () { hata('Seminer bilgisi şu an yüklenemedi. Biraz sonra tekrar deneyin.'); });
  }

  function ciz(s) {
    var d = new Date(ev.starts_at);
    var gun = d.toLocaleDateString('tr-TR', Object.assign({ day: 'numeric', month: 'long', weekday: 'long' }, tz));
    var wd = d.toLocaleDateString('tr-TR', Object.assign({ weekday: 'long' }, tz));
    var hm = d.toLocaleTimeString('tr-TR', Object.assign({ hour: '2-digit', minute: '2-digit' }, tz));
    var fmt = ev.format === 'goruntulu' ? 'Görüntülü' : ev.format === 'sesli' ? 'Sesli' : 'Yazılı';
    var tur = ev.seminar ? 'Annebek Semineri' : 'Canlı soru-cevap';
    var ucretli = ev.price_try > 0;
    // Abonelere özel seminer (Berkay 10.12.2026): başlamadan 48 saat önceye kadar yalnız uzmanın aboneleri; boş yer kalırsa sonra herkese biletle
    var aboneOzel = !!ev.subs_only;
    var aboneAcilis = aboneOzel ? new Date(ev.subs_open_at || (new Date(ev.starts_at).getTime() - 48 * 3600e3)) : null;
    var abonePencere = aboneOzel && aboneAcilis > new Date();
    var alan = uzman ? U.alan(uzman) : (ev.expert_title || '');
    document.title = ev.title + ' · Annebek';
    var md = document.querySelector('meta[name=description]');
    if (md) md.setAttribute('content', ev.title + ' · ' + (ev.expert_name || '') + ' · ' + gun + ' ' + hm);

    if (window.AnnebekSepet && (ev.i_joined || odeme === 'ok')) window.AnnebekSepet.sil(id); // bilet alındı: sepet boşalır
    var sol = '<div><div class="crumb"><a href="uzman-seminerleri.html">Seminerler</a>' + (alan ? ' / ' + esc(alan) : '') + '</div>'
      + '<div class="tagw">' + (aboneOzel ? '<span class="abone">Abonelere özel</span>' : '') + '<span>' + tur + '</span><span>' + fmt + '</span>' + (ucretli ? '<span>Ücretli</span>' : '<span class="ucretsiz">Ücretsiz</span>') + '</div>'
      + '<h1>' + esc(ev.title) + '</h1>'
      + '<a class="who2" href="uzman.html?u=' + encodeURIComponent(ev.expert_id) + '"><img src="' + esc(U.foto(uzman && uzman.photo_path)) + '" alt=""><span><b>' + esc(ev.expert_name) + '</b><small>' + esc(alan) + (uzman ? ' · Diploması doğrulandı' : '') + '</small></span></a>'
      + '<div class="facts2"><div><small>Tarih</small><b>' + esc(gun) + '</b></div><div><small>Saat</small><b>' + esc(hm) + ' · ' + ev.duration_min + ' dk</b></div><div><small>Biçim</small><b>' + fmt + '</b></div></div>'
      + (ev.description ? '<p class="semdesc">' + esc(ev.description) + '</p>' : '')
      + (ev.seminar ? '<p class="fine" style="margin:-6px 0 16px">Genel bilgilendirme semineridir. Kişiye özel teşhis ve tedavi yapılmaz.</p>' : '')
      + '<div class="info"><b>Nasıl katılırım?</b> ' + (ucretli ? 'Bileti aldıktan sonra' : 'Yerinizi ayırdıktan sonra') + ' "Uygulamada seminere katıl" düğmesi Annebek\'i açar. Yayın uygulamada yapılır; sorunuzu orada yazarsınız.</div></div>';

    // ---------- Sepet (annebek.app/sepet.html?e=<id>; Tami şartı 21.12.2026: katalog -> sepet -> ödeme sayfası) ----------
    if (window.SEPET) {
      var satilir = ucretli && !abonePencere && !(ev.i_joined || odeme === 'ok') && !(ev.capacity > 0 && ev.joined_count >= ev.capacity);
      if (!satilir) { location.replace('seminer.html?e=' + encodeURIComponent(id) + (odeme ? '&odeme=' + encodeURIComponent(odeme) : '')); return; }
      return sepetCiz(s, gun, hm, fmt, tur, alan);
    }
    var sag = '';
    var biletli = ev.i_joined || (odeme === 'ok');
    if (odeme === 'iade') sag += '<div class="warn2">Bu seminere biletiniz zaten vardı ya da seminer sona erdi. Ödemeniz kartınıza iade edilecek.</div>';
    if (odeme === 'hata') sag += '<div class="warn2">Ödeme tamamlanmadı, kartınızdan çekim yapılmadı. Tekrar deneyebilirsiniz.</div>';
    var dolu = ev.capacity > 0 && ev.joined_count >= ev.capacity;
    var koltuk = '';
    if (ev.capacity > 0) {
      var kalan = Math.max(0, ev.capacity - ev.joined_count), yuzde = Math.min(100, Math.round(ev.joined_count * 100 / ev.capacity));
      koltuk = '<div class="seat">' + (kalan ? kalan + ' yer kaldı · ' + ev.joined_count + ' kişi kayıtlı' : 'Kontenjan doldu') + '</div><div class="bar2"><i style="width:' + yuzde + '%"></i></div>';
    } else if (ev.joined_count > 0) koltuk = '<div class="seat">' + ev.joined_count + ' kişi kayıtlı</div><div class="bar2"><i style="width:100%"></i></div>';
    var erken = !aboneOzel && ev.public_open_at && new Date(ev.public_open_at) > new Date()
      ? '<p class="fine">Premium üyeler hemen, herkes ' + new Date(ev.public_open_at).toLocaleString('tr-TR', Object.assign({ day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }, tz)) + ' itibarıyla kayıt olabilir.</p>' : '';

    if (biletli) {
      sag += '<div class="ok2"><b>' + (ucretli ? 'Biletiniz hazır' : 'Kaydınız hazır') + '</b>' + esc(wd.charAt(0).toLocaleUpperCase('tr-TR') + wd.slice(1)) + ' ' + esc(hm) + ' · Annebek hesabınıza tanımlandı.</div>'
        + '<a class="bbtn" href="' + ac() + '">Uygulamada seminere katıl</a>'
        + '<button class="bbtn sec" id="takvim" type="button">Takvimime ekle</button>'
        + '<a class="bbtn sec" href="' + esc(gtakvim()) + '" target="_blank" rel="noopener">Google Takvim\'e ekle</a>'
        + '<a class="bbtn sec" href="biletlerim.html">Biletlerim</a>'
        + '<p class="fine">Yayından önce hatırlatma bildirimi gelir. Uygulamaya ' + (s && s.email ? '<b>' + esc(s.email) + '</b> ile' : 'bileti aldığınız hesapla') + ' girin; tekrar ödeme istenmez.</p>';
    } else if (abonePencere) {
      var acilisYazi = aboneAcilis.toLocaleString('tr-TR', Object.assign({ day: 'numeric', month: 'long', weekday: 'long', hour: '2-digit', minute: '2-digit' }, tz));
      sag += '<div class="price">Abonelere özel</div>' + koltuk
        + '<div class="info">Bu seminer ' + esc(ev.expert_name) + ' abonelerine özel; aboneler bilet almadan katılır. Abonelik Annebek uygulamasından alınır.'
        + (ucretli ? ' Boş yer kalırsa <b>' + esc(acilisYazi) + '</b> itibarıyla herkese biletle açılır.' : '') + '</div>'
        + '<a class="bbtn" href="' + ac() + '">Uygulamada abone ol</a>';
    } else if (!ucretli) {
      sag += '<div class="price">Ücretsiz</div>' + koltuk
        + (dolu ? '<button class="bbtn" disabled>Kontenjan doldu</button>' : '<a class="bbtn" href="' + ac() + '">Uygulamada katıl</a>')
        + erken + '<p class="fine">Kayıt Annebek uygulamasında tek dokunuşla yapılır. Uygulama yoksa düğme sizi indirme sayfasına götürür.</p>';
    } else {
      // Sepet her zaman görünür (Tami şartı 21.12.2026); ödeme kapalıyken sunucu ödemeyi başlatmaz, nedenini yazar
      var w = webFiyati(ev.price_try);
      sag += '<div class="price">' + tl(w) + '<s>' + tl(anneFiyati(ev.price_try)) + '</s></div><span class="ptag">' + indAd() + '</span>' + (indirim === 15 ? '' : '<span class="ptag p15">Premium üyelere %15</span>')
        + '<ul class="perks"><li>Kartınla güvenle öde, tek çekim</li><li>Bilet anında Annebek hesabına tanımlanır</li><li>Seminer yapılmazsa ücret iadesi</li></ul>'
        + koltuk + (dolu ? '<button class="bbtn" disabled>Kontenjan doldu</button>' : '<a class="bbtn" href="sepet.html?e=' + encodeURIComponent(id) + '">Sepete ekle · ' + tl(w) + '</a>')
        + '<a class="bbtn sec" href="' + ac() + '">Uygulamada aç</a>' + erken
        + '<p class="fine">Ödeme lisanslı bir ödeme kuruluşunun güvenli ödeme sayfasında, 3D Secure ile yapılır. Bilet, Annebek hesabınıza tanımlanır; uygulamada tekrar ödeme istenmez. Sepette "Ödemeye geç" düğmesine basarak <a href="on-bilgilendirme.html">Ön Bilgilendirme Formu</a>\'nu ve <a href="mesafeli-satis.html">Mesafeli Satış Sözleşmesi</a>\'ni kabul etmiş olursunuz. <a href="iade-iptal.html">Teslimat ve İade Şartları</a></p><img src="img/odeme-logolari.svg" width="300" height="32" alt="Mastercard, Visa, American Express, Troy" style="display:block;max-width:100%;height:auto;margin:10px auto 0;background:#fff;border-radius:10px;padding:6px 10px;box-sizing:border-box">';
    }
    if (!biletli && ucretli && !abonePencere) {
      sag += s ? '<p class="hesapsat">' + esc(s.email || 'Annebek hesabı') + ' ile giriş yapıldı · <button type="button" id="cikis">Çıkış</button></p>'
        : '<p class="hesapsat">Bilet aldınız mı? <button type="button" id="kontrol">Giriş yapıp biletinizi görün</button></p>';
    }
    $('band').hidden = !(ucretli && !biletli && !abonePencere);
    box.innerHTML = sol + '<aside class="buy" id="buy">' + sag + '</aside>';

    if ($('al')) $('al').onclick = function () { s ? biletAl(s) : girisAc('al'); };
    if ($('kontrol')) $('kontrol').onclick = function () { girisAc('kontrol'); };
    if ($('cikis')) $('cikis').onclick = function () { cikis(); yukle(); };
    if ($('takvim')) $('takvim').onclick = function () { takvim(); };
  }

  var IKON = {
    kilit: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
    bilet: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8a2 2 0 0 0 2-2h12a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H6a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z"/><path d="M10 6v12" stroke-dasharray="2 2"/></svg>',
    iade: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/></svg>',
    kart: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/></svg>',
    takvim: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>',
    saat: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/></svg>',
    yayin: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/></svg>',
    kisi: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>'
  };
  function adimlar(n) {
    return '<ol class="adim2">' + ['Sepet', 'Ödeme', 'Bilet'].map(function (t, i) {
      return '<li class="' + (i < n ? 'bitti' : i === n ? 'on' : '') + '"><i>' + (i + 1) + '</i><span>' + t + '</span></li>';
    }).join('') + '</ol>';
  }
  function bosSepet(not) {
    document.title = 'Sepetim · Annebek';
    $('band').hidden = true;
    box.innerHTML = '<div class="sepetbos">' + adimlar(0)
      + (not ? '<div class="warn2">' + esc(not) + '</div>' : '')
      + '<div class="bosk"><span class="bosik">' + IKON.bilet + '</span><h1>Sepetiniz boş</h1>'
      + '<p>Uzman seminerlerine göz atın, katılmak istediğiniz seminerin biletini sepete ekleyin. Web\'e özel %10 indirim (Premium üyelere %15) sepette otomatik uygulanır.</p>'
      + '<a class="bbtn" href="uzman-seminerleri.html">Seminerlere göz at</a></div></div>';
  }

  // Ödeme sayfasının adreslerini (DNS + bağlantı) ve ödeme fonksiyonunu anne sepetteyken önceden ısıt:
  // bazı ağlarda DNS çözümü saniyeler sürüyor, "Ödemeye geç"e basınca beklenmesin.
  function odemeIsit() {
    [['preconnect', 'https://portal.tami.com.tr'], ['preconnect', 'https://paymentapi.tami.com.tr'], ['dns-prefetch', 'https://mp-sdk.masterpassturkiye.com']].forEach(function (x) {
      var l = document.createElement('link'); l.rel = x[0]; l.href = x[1]; if (x[0] === 'preconnect') l.crossOrigin = 'anonymous'; document.head.appendChild(l);
      if (x[0] === 'preconnect') { var l2 = document.createElement('link'); l2.rel = 'preconnect'; l2.href = x[1]; document.head.appendChild(l2); }
    });
    try { fetch(A.url + '/functions/v1/odeme', { method: 'OPTIONS' }).catch(function () {}); } catch (e) {}
  }
  var isitildi = 0;
  function odemeIsitAra() { if (Date.now() - isitildi > 8000) { isitildi = Date.now(); odemeIsit(); } }

  function sepetCiz(s, gun, hm, fmt, tur, alan) {
    document.title = 'Sepetim · Annebek';
    var af = anneFiyati(ev.price_try), wf = webFiyati(ev.price_try), ind = Math.round((af - wf) * 100) / 100;
    var kalan = ev.capacity > 0 ? Math.max(0, ev.capacity - ev.joined_count) : 0;
    var yil = new Date(ev.starts_at).toLocaleDateString('tr-TR', Object.assign({ year: 'numeric' }, tz));
    var sol = '<div class="sepetsol">'
      + '<div class="crumb"><a href="uzman-seminerleri.html">Seminerler</a> / <a href="seminer.html?e=' + encodeURIComponent(id) + '">' + esc(ev.title) + '</a> / Sepetim</div>'
      + adimlar(0)
      + '<div class="sepetbas"><h1>Sepetim</h1><span>1 ürün</span></div>'
      + (degisti ? '<div class="info">Bir siparişte bir seminer bileti alınır. Sepetinizdeki önceki seminerin yerine bu seminer eklendi.</div>' : '')
      + '<article class="sepetkalem2">'
      + '<a class="skfoto" href="seminer.html?e=' + encodeURIComponent(id) + '"><img src="' + esc(U.foto(uzman && uzman.photo_path)) + '" alt="' + esc(ev.expert_name) + '"></a>'
      + '<div class="skbilgi"><div class="tagw"><span>' + tur + '</span><span>' + fmt + '</span><span>Online · canlı</span></div>'
      + '<a class="ad" href="seminer.html?e=' + encodeURIComponent(id) + '">' + esc(ev.title) + '</a>'
      + '<div class="skuzman">' + esc(ev.expert_name) + (alan ? ' · ' + esc(alan) : '') + (uzman ? ' · <em>Diploması doğrulandı</em>' : '') + '</div>'
      + '<ul class="skbil">'
      + '<li>' + IKON.takvim + esc(gun) + ' ' + esc(yil) + '</li>'
      + '<li>' + IKON.saat + esc(hm) + ' (Türkiye saati) · ' + ev.duration_min + ' dakika</li>'
      + '<li>' + IKON.yayin + fmt + ' yayın, Annebek uygulamasında</li>'
      + '<li>' + IKON.kisi + 'Online seminer bileti · 1 kişilik' + (kalan ? ' · <b>' + kalan + ' yer kaldı</b>' : '') + '</li>'
      + '</ul>'
      + '<div class="skalt"><span class="adetk">Adet <b>1</b></span><button type="button" class="kaldir" id="kaldir">Sepetten çıkar</button></div></div>'
      + '<div class="kfiyat">' + tl(wf) + '<s>' + tl(af) + '</s><span class="ind10">' + (indirim === 15 ? 'Premium %15' : '%10 web indirimi') + '</span></div>'
      + '</article>'
      + (ev.description ? '<div class="skdetay"><h2>Seminer hakkında</h2><p>' + esc(ev.description) + '</p>'
        + (ev.seminar ? '<p class="fine">Genel bilgilendirme semineridir. Kişiye özel teşhis ve tedavi yapılmaz.</p>' : '') + '</div>' : '')
      + '<div class="skdetay"><h2>Bilet bilgileri</h2><dl class="skliste">'
      + '<dt>Ne alıyorum?</dt><dd>Bu seminere canlı, online katılım hakkı (1 kişi). Seminer sonunda sorularınızı uzmana yazabilirsiniz.</dd>'
      + '<dt>Teslimat</dt><dd>Dijital. Ödeme onaylanınca bilet anında Annebek hesabınıza tanımlanır; kargo yoktur.</dd>'
      + '<dt>Katılım</dt><dd>Seminer saatinde Annebek uygulamasında "Seminere katıl" düğmesiyle. Yayından önce hatırlatma bildirimi gelir.</dd>'
      + '<dt>İptal ve iade</dt><dd>Seminer yapılmazsa ücretin tamamı kartınıza iade edilir. 14 gün içinde ve seminer başlamadan önce cayma hakkınız vardır. <a href="iade-iptal.html">Teslimat ve iade şartları</a></dd>'
      + '<dt>Satıcı</dt><dd>Aynur Sönmez (Annebek, şahıs işletmesi) · Şahinbey VD 7780311019 · <a href="tel:+905323899859">0532 389 98 59</a> · <a href="mailto:miniktabak.app@gmail.com">miniktabak.app@gmail.com</a></dd>'
      + '</dl></div>'
      + '<a class="devam" href="uzman-seminerleri.html">&larr; Seminerlere dön</a>'
      + '</div>';
    var sag = '<h2 class="ozet">Sipariş özeti</h2>'
      + '<div class="satir"><span>Seminer bileti × 1</span><span>' + tl(af) + '</span></div>'
      + '<div class="satir ind"><span>' + indAd() + '</span><span>−' + tl(ind) + '</span></div>'
      + '<div class="satir"><span>Teslimat</span><span>Dijital · ücretsiz</span></div>'
      + '<div class="satir top"><span>Toplam</span><span>' + tl(wf) + '</span></div>'
      + '<p class="kdv">Tüm vergiler dahil. Ödeme tek çekimdir.</p>';
    if (!s) {
      sag += '<div class="girisk"><b>Giriş yapın</b><p>Bilet, Annebek uygulamasında kullandığınız hesaba tanımlanır. E-postanıza gelen kodla şifresiz giriş yapın.</p>'
        + '<button class="bbtn" id="sgiris" type="button">Giriş yap ve devam et</button></div>';
    } else {
      sag += '<p class="hesapsat">' + esc(s.email || 'Annebek hesabı') + ' ile giriş yapıldı · <button type="button" id="cikis">Çıkış</button></p>'
        + '<label for="tel" class="etiket">Cep telefonunuz</label>'
        + '<input id="tel" class="girdi" type="tel" inputmode="tel" autocomplete="tel" placeholder="05xx xxx xx xx">'
        + '<p class="fine" style="margin-top:6px">Yalnız ödeme sayfasında kart doğrulaması için kullanılır.</p>'
        + '<label class="onay"><input type="checkbox" id="sozlesme"> <span><a href="on-bilgilendirme.html" target="_blank">Ön Bilgilendirme Formu</a>\'nu ve <a href="mesafeli-satis.html" target="_blank">Mesafeli Satış Sözleşmesi</a>\'ni okudum, kabul ediyorum.</span></label>'
        + '<button class="bbtn" id="al" type="button">' + IKON.kilit + 'Güvenli ödemeye geç · ' + tl(wf) + '</button>';
    }
    sag += '<ul class="guven">'
      + '<li>' + IKON.kilit + '<span><b>3D Secure ile güvenli ödeme</b>Lisanslı ödeme kuruluşunun ödeme sayfasında</span></li>'
      + '<li>' + IKON.kart + '<span><b>Kart bilgisi bize gelmez</b>Annebek kart bilgisi görmez, saklamaz</span></li>'
      + '<li>' + IKON.bilet + '<span><b>Anında bilet</b>Ödeme onaylanınca hesabınızda</span></li>'
      + '<li>' + IKON.iade + '<span><b>İade güvencesi</b>Seminer yapılmazsa ücret iadesi</span></li>'
      + '</ul>'
      + '<img src="img/odeme-logolari.svg" width="300" height="32" alt="Mastercard, Visa, American Express, Troy" class="sepetlogo">';
    $('band').hidden = true;
    box.innerHTML = sol + '<aside class="buy ozetk" id="buy">' + sag + '</aside>';
    $('kaldir').onclick = function () { if (window.AnnebekSepet) window.AnnebekSepet.sil(id); id = null; bosSepet(); };
    if ($('sgiris')) $('sgiris').onclick = function () { girisAc('sepet'); };
    if ($('cikis')) $('cikis').onclick = function () { cikis(); yukle(); };
    odemeIsitAra();
    ['tel', 'sozlesme', 'al'].forEach(function (k) { var e = $(k); if (e) { e.addEventListener('focus', odemeIsitAra); e.addEventListener('pointerdown', odemeIsitAra); e.addEventListener('change', odemeIsitAra); } });
    if ($('al')) $('al').onclick = function () {
      var hata2 = $('serr'); if (hata2) hata2.remove();
      var uyar = function (t) { var p = document.createElement('div'); p.id = 'serr'; p.className = 'warn2'; p.textContent = t; $('buy').insertBefore(p, $('al')); };
      var t = ($('tel').value || '').replace(/\D/g, '').replace(/^90/, '').replace(/^0/, '');
      if (t && !/^5\d{9}$/.test(t)) { $('tel').style.borderColor = '#B42318'; return uyar('Cep telefonunu 05xx xxx xx xx biçiminde yazın.'); }
      if (!$('sozlesme').checked) return uyar('Devam etmek için sözleşmeleri onaylayın.');
      biletAl(s, t ? '0' + t : '');
    };
  }

  // Ödeme kuruluşu annenin cep telefonunu ister (kayıtlı kart doğrulaması); hesapta yoksa bir kez sorulur, yalnız bu ödeme için gider.
  function telefonSor(s, mesaj) {
    var eski = $('telkutu'); if (eski) eski.remove();
    var d = document.createElement('div'); d.id = 'telkutu'; d.className = 'info'; d.style.marginTop = '12px';
    d.innerHTML = '<label for="tel" style="display:block;font-weight:700;margin-bottom:6px">Cep telefonunuz</label>'
      + '<input id="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="05xx xxx xx xx" style="width:100%;box-sizing:border-box;padding:12px;border-radius:12px;border:1px solid #ddd;font-size:16px">'
      + '<p class="fine" style="margin:6px 0 10px">Ödeme sayfasında kart doğrulaması için kullanılır.</p>'
      + '<button class="bbtn" id="telgit" type="button">Ödemeye geç</button>';
    if (mesaj) { var m = document.createElement('div'); m.className = 'warn2'; m.textContent = mesaj; d.insertBefore(m, d.firstChild); }
    $('buy').appendChild(d);
    $('tel').focus();
    $('telgit').onclick = function () {
      var t = ($('tel').value || '').replace(/\D/g, '').replace(/^90/, '').replace(/^0/, '');
      if (!/^5\d{9}$/.test(t)) { $('tel').style.borderColor = '#B42318'; return; }
      d.remove(); biletAl(s, '0' + t);
    };
  }

  function biletAl(s, telefon) {
    var b = $('al'), etiket = b ? b.innerHTML : '';
    if (b) { b.disabled = true; b.textContent = 'Ödeme sayfası açılıyor…'; }
    var bek = $('bekle');
    if (!bek && b && b.parentNode) { bek = document.createElement('p'); bek.id = 'bekle'; bek.className = 'fine'; bek.setAttribute('role', 'status'); bek.style.cssText = 'margin:8px 0 0;text-align:center'; b.parentNode.insertBefore(bek, b.nextSibling); }
    if (bek) bek.textContent = 'Güvenli ödeme sayfası açılıyor, birkaç saniye sürebilir. Lütfen bu sayfayı kapatmayın.';
    var bekKaldir = function () { var x = $('bekle'); if (x) x.remove(); };
    var govde = { action: 'seminer_baslat', event_id: id };
    if (telefon) govde.telefon = telefon;
    fetch(A.url + '/functions/v1/odeme', { method: 'POST', headers: hdr(s.access_token), body: JSON.stringify(govde) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { j._st = r.status; return j; }); })
      .then(function (j) {
        if (j.payment_url) { location.href = j.payment_url; return; }
        bekKaldir();
        if (j._st === 401) { cikis(); return girisAc('al'); }
        if (j.zaten) return yukle();
        if (j.telefon_gerekli) { if (b) { b.disabled = false; b.innerHTML = etiket; } if (window.SEPET && $('tel')) { $('tel').style.borderColor = '#B42318'; $('tel').focus(); var p0 = document.createElement('div'); p0.id = 'serr'; p0.className = 'warn2'; p0.textContent = j.error || 'Cep telefonunuzu yazın.'; $('buy').insertBefore(p0, b); return; } return telefonSor(s, telefon ? j.error : ''); }
        if (b) { b.disabled = false; b.textContent = 'Tekrar dene'; }
        var p = document.createElement('div'); p.className = 'warn2'; p.textContent = j.error || 'Ödeme başlatılamadı. Biraz sonra tekrar deneyin.';
        $('buy').insertBefore(p, $('buy').firstChild);
      })
      .catch(function () { bekKaldir(); if (b) { b.disabled = false; b.textContent = 'Tekrar dene'; } });
  }
  // Ödeme sayfasından geri tuşuyla dönülürse düğme "açılıyor" hâlinde takılı kalmasın
  window.addEventListener('pageshow', function (e) { if (e.persisted && $('bekle')) location.reload(); });

  // Google Takvim'e tek dokunuşla ekleme bağlantısı (Android'de doğrudan Google Takvim açılır)
  function gtakvim(bt) {
    var E = bt || ev, I = bt ? bt.event_id : id, AC = bt ? 'ac.html?e=' + encodeURIComponent(I) + '&t=' + encodeURIComponent(E.title || '') : ac();
    var d = new Date(E.starts_at), e = new Date(d.getTime() + (E.duration_min || 60) * 60000);
    var f = function (t) { return t.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); };
    return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(E.title + ' · Annebek')
      + '&dates=' + f(d) + '/' + f(e) + '&details=' + encodeURIComponent('Annebek uygulamasında canlı seminer. Katılmak için: https://annebek.app/' + AC)
      + '&location=' + encodeURIComponent('Annebek uygulaması');
  }

  function takvim(bt) {
    var E = bt || ev, I = bt ? bt.event_id : id, AC = bt ? 'ac.html?e=' + encodeURIComponent(I) + '&t=' + encodeURIComponent(E.title || '') : ac();
    var d = new Date(E.starts_at), e = new Date(d.getTime() + (E.duration_min || 60) * 60000);
    var f = function (t) { return t.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); };
    var t = function (x) { return String(x || '').replace(/[\\;,]/g, function (c) { return '\\' + c; }).replace(/\r?\n/g, '\\n'); };
    var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Annebek//Seminer//TR', 'BEGIN:VEVENT', 'UID:' + I + '@annebek.app', 'DTSTAMP:' + f(new Date()),
      'DTSTART:' + f(d), 'DTEND:' + f(e), 'SUMMARY:' + t(E.title + ' · Annebek'), 'DESCRIPTION:' + t('Annebek uygulamasında. Katılmak için: https://annebek.app/' + AC),
      'URL:https://annebek.app/seminer.html?e=' + I, 'BEGIN:VALARM', 'TRIGGER:-PT15M', 'ACTION:DISPLAY', 'DESCRIPTION:' + t(E.title), 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar;charset=utf-8' }));
    a.download = 'annebek-seminer.ics';
    document.body.appendChild(a); a.click(); a.remove();
  }

  // ---------- Biletlerim (annebek.app/biletlerim.html; Berkay 21.12.2026) ----------
  function biletlerYukle() {
    document.title = 'Biletlerim · Annebek';
    return oturum().then(function (s) {
      if (!s) {
        box.innerHTML = '<div class="sepetbos">'
          + '<div class="bosk"><span class="bosik">' + IKON.bilet + '</span><h1>Biletlerim</h1>'
          + '<p>Aldığınız seminer biletlerini görmek için Annebek hesabınızla giriş yapın. Uygulamadan ya da siteden aldığınız biletlerin hepsi burada görünür.</p>'
          + '<button class="bbtn" id="bgiris" type="button">Giriş yap</button></div></div>';
        $('bgiris').onclick = function () { girisAc('biletler'); };
        return;
      }
      return rpc('my_tickets', {}, s.access_token).catch(function (st) { if (st === 401) { cikis(); return biletlerYukle().then(function () { return null; }); } throw st; })
        .then(function (l) { if (l) biletlerCiz(s, l); });
    }).catch(function () { hata('Biletleriniz şu an yüklenemedi. Biraz sonra tekrar deneyin.'); });
  }
  function biletlerCiz(s, l) {
    var simdi = Date.now();
    var bitis = function (t) { return new Date(t.starts_at).getTime() + (t.duration_min || 60) * 60000; };
    var yak = l.filter(function (t) { return bitis(t) > simdi && t.status === 'gecerli' && !t.cancelled; }).reverse();
    var gec = l.filter(function (t) { return yak.indexOf(t) < 0; });
    var kanal = { web: 'annebek.app', ios: 'App Store', android: 'Google Play' };
    var kart = function (t, yakin) {
      var d = new Date(t.starts_at);
      var gun = d.toLocaleDateString('tr-TR', Object.assign({ day: 'numeric', month: 'long', year: 'numeric', weekday: 'long' }, tz));
      var hm = d.toLocaleTimeString('tr-TR', Object.assign({ hour: '2-digit', minute: '2-digit' }, tz));
      var fmt = t.format === 'goruntulu' ? 'Görüntülü' : t.format === 'sesli' ? 'Sesli' : 'Yazılı';
      var durum = t.cancelled ? ['iptal', 'Seminer iptal edildi · ücret iade edilir'] : t.status === 'iade_edilecek' ? ['iade', 'İade ediliyor'] : t.status === 'iade_edildi' ? ['iade', 'İade edildi'] : yakin ? ['ok', 'Geçerli'] : ['gecti', 'Seminer tamamlandı'];
      var acl = 'ac.html?e=' + encodeURIComponent(t.event_id) + '&t=' + encodeURIComponent(t.title || '');
      return '<article class="bilet' + (yakin ? '' : ' eski') + '">'
        + '<div class="btarih"><b>' + esc(d.toLocaleDateString('tr-TR', Object.assign({ day: 'numeric' }, tz))) + '</b><small>' + esc(d.toLocaleDateString('tr-TR', Object.assign({ month: 'short' }, tz))) + '</small><span>' + esc(hm) + '</span></div>'
        + '<div class="bgovde"><span class="bdurum ' + durum[0] + '">' + durum[1] + '</span>'
        + '<a class="ad" href="seminer.html?e=' + encodeURIComponent(t.event_id) + '">' + esc(t.title) + '</a>'
        + '<div class="skuzman">' + esc(t.expert_name || '') + '</div>'
        + '<ul class="skbil"><li>' + IKON.takvim + esc(gun) + '</li><li>' + IKON.saat + esc(hm) + ' (Türkiye saati) · ' + (t.duration_min || 60) + ' dakika</li><li>' + IKON.yayin + fmt + ' yayın, Annebek uygulamasında</li></ul>'
        + '<dl class="bmeta"><div><dt>Bilet no</dt><dd>' + esc(t.bilet_no) + '</dd></div><div><dt>Kişi</dt><dd>1</dd></div><div><dt>Ödenen</dt><dd>' + tl(Number(t.price_try)) + '</dd></div><div><dt>Alındığı yer</dt><dd>' + esc(kanal[t.platform] || t.platform) + '</dd></div></dl>'
        + (yakin ? '<div class="beylem"><a class="bbtn" href="' + acl + '">Uygulamada seminere katıl</a><button class="bbtn sec" type="button" data-tk="' + esc(t.event_id) + '">Takvimime ekle</button><a class="bbtn sec" href="' + esc(gtakvim(t)) + '" target="_blank" rel="noopener">Google Takvim\'e ekle</a></div>' : '')
        + '</div></article>';
    };
    box.innerHTML = '<div class="biletler">'
      + '<div class="crumb"><a href="uzman-seminerleri.html">Seminerler</a> / Biletlerim</div>'
      + '<div class="sepetbas"><h1>Biletlerim</h1><span>' + l.length + ' bilet</span></div>'
      + '<p class="hesapsat" style="margin-top:0">' + esc(s.email || 'Annebek hesabı') + ' ile giriş yapıldı · <button type="button" id="cikis">Çıkış</button></p>'
      + (l.length ? '' : '<div class="bosk"><span class="bosik">' + IKON.bilet + '</span><h2>Henüz biletiniz yok</h2><p>Bir seminer biletini aldığınızda burada görünür.</p><a class="bbtn" href="uzman-seminerleri.html">Seminerlere göz at</a></div>')
      + (yak.length ? '<h2 class="bbas">Yaklaşan seminerler</h2>' + yak.map(function (t) { return kart(t, true); }).join('') : '')
      + (gec.length ? '<h2 class="bbas">Geçmiş ve iade</h2>' + gec.map(function (t) { return kart(t, false); }).join('') : '')
      + '<div class="info" style="margin-top:20px"><b>Nasıl katılırım?</b> Seminer saatinde "Uygulamada seminere katıl" düğmesi Annebek uygulamasını açar. Uygulamaya bu hesapla girin; tekrar ödeme istenmez. Yayından önce hatırlatma bildirimi gelir. Sorunuz olursa <a href="tel:+905323899859">0532 389 98 59</a> · <a href="mailto:miniktabak.app@gmail.com">miniktabak.app@gmail.com</a></div>'
      + '</div>';
    $('cikis').onclick = function () { cikis(); biletlerYukle(); };
    Array.prototype.forEach.call(box.querySelectorAll('[data-tk]'), function (b) {
      b.onclick = function () { var t = l.filter(function (x) { return x.event_id === b.getAttribute('data-tk'); })[0]; if (t) takvim(t); };
    });
  }

  // ---------- E-posta koduyla giriş ----------
  var g = $('giris'), mail = '';
  function gHata(t) { $('gerr').textContent = t || ''; }
  function girisAc(neden) {
    bekleyen = neden; gHata('');
    $('gform1').hidden = false; $('gform2').hidden = true;
    $('gtext').textContent = 'E-postanızı yazın, size giriş kodu gönderelim. Annebek hesabınız yoksa bu e-postayla hemen açılır; uygulamaya da aynı e-postayla girersiniz.' + (neden === 'al' || neden === 'sepet' ? ' Bilet bu hesaba tanımlanır.' : neden === 'biletler' ? ' Bu hesaptaki biletleriniz görünür.' : '');
    g.hidden = false; setTimeout(function () { $('gmail').focus(); }, 50);
  }
  function girisKapat() { g.hidden = true; }
  $('gkapat').onclick = girisKapat;
  g.addEventListener('click', function (e) { if (e.target === g) girisKapat(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !g.hidden) girisKapat(); });
  $('gdon').onclick = function () { $('gform1').hidden = false; $('gform2').hidden = true; gHata(''); };
  $('gform1').onsubmit = function (e) {
    e.preventDefault();
    mail = $('gmail').value.trim().toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail)) return gHata('Geçerli bir e-posta yazın.');
    var b = this.querySelector('button'); b.disabled = true; gHata('');
    auth('otp', { email: mail, create_user: true }).then(function () {
      $('gform1').hidden = true; $('gform2').hidden = false;
      $('gtext').textContent = mail + ' adresine gelen kodu yazın. Gelmediyse gereksiz klasörüne bakın.';
      setTimeout(function () { $('gkod').focus(); }, 50);
    }).catch(function (x) {
      if (x.status === 429) gHata('Çok sık denendi. Bir dakika sonra tekrar deneyin.');
      else if (x.status === 422 || x.status === 400) gHata('Bu e-postaya kod gönderilemedi. E-postayı kontrol edip tekrar deneyin.');
      else gHata('Kod gönderilemedi. Biraz sonra tekrar deneyin.');
    }).then(function () { b.disabled = false; });
  };
  $('gform2').onsubmit = function (e) {
    e.preventDefault();
    var kod = $('gkod').value.replace(/\D/g, '');
    if (kod.length < 6) return gHata('Kodu eksiksiz yazın.');
    var b = this.querySelector('button'); b.disabled = true; gHata('');
    auth('verify', { type: 'email', email: mail, token: kod }).then(function (j) {
      var s = yaz(j); girisKapat();
      var n = bekleyen; bekleyen = null;
      return yukle().then(function () { if (n === 'al' && ev && !ev.i_joined && acik) biletAl(s); });
    }).catch(function () { gHata('Kod yanlış ya da süresi doldu. Tekrar deneyin.'); }).then(function () { b.disabled = false; });
  };

  yukle();
})();
