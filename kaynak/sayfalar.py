# Özellik sayfaları ve "Uzman ol" sayfasını üretir: python3 kaynak/sayfalar.py (depo kökünden)
# Ortak üst menü, alt bilgi, mağaza düğmeleri ve paylaşım etiketleri burada. Metni değiştirince yeniden çalıştırın.
# Kural (09.12.2026 Berkay): sitede uzman geliri / oranı ve uzman koduna Premium hediyesi YAZILMAZ.
import re, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
idx = open('index.html', encoding='utf-8').read()
STORES = re.search(r'<div class="stores">.*?</div>', idx, re.S).group(0)
EVSCRIPT = [s for s in re.findall(r'<script>.*?</script>', idx, re.S) if "getElementById('ev-list')" in s][0]
SITE = 'https://annebek.app/'

def nav(on):
    items = [('index.html#ozellikler', 'Özellikler', 'ozellik'), ('uzman-seminerleri.html', 'Seminerler', 'seminer'),
             ('index.html#uzmanlar', 'Uzmanlar', ''), ('uzman-ol.html', 'Uzman ol', 'uzmanol'), ('index.html#destek', 'Destek', '')]
    return ''.join(f'<a href="{h}"{" class=on" if k and k == on else ""}>{t}</a>' for h, t, k in items) + '<a href="hesap/" class="login">Giriş yap</a>'

FEATS = [('bebek-takibi.html', 'Bebek takibi', 'Emzirme, uyku, bez, büyüme'), ('hamilelik.html', 'Hamilelik', 'Hafta hafta rehber'),
         ('tarifler.html', 'Tarifler', '1.100+ yaşa uygun tarif'), ('anne-bul.html', 'Anne bul', 'Yakınınızdaki anneler'),
         ('uzman-seminerleri.html', 'Uzman seminerleri', 'Canlı soru-cevap')]

def page(file, title, desc, on, body, image='img/paylasim.jpg?v=6', scripts=''):
    return f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{file}">
<link rel="icon" type="image/png" href="img/ikon-64.png?v=6"><link rel="apple-touch-icon" href="img/ikon-180.png?v=6">
<meta name="theme-color" content="#D63C78">
<meta property="og:type" content="website"><meta property="og:site_name" content="Annebek"><meta property="og:locale" content="tr_TR">
<meta property="og:url" content="{SITE}{file}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{image}"><meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6837655660">
<link rel="stylesheet" href="sayfa.css">
<link rel="preload" href="font/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="font/jakarta-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="c5.css">
</head><body>
<div class="top" id="top"><div class="wrap">
<a class="brand" href="./"><img src="img/ikon.png?v=6" alt=""><b>Anne<span>bek</span></b></a>
<a class="mlogin" href="hesap/">Giriş yap</a><button class="burger" id="burger" aria-label="Menü" aria-expanded="false"><i></i><i></i><i></i></button>
<nav>{nav(on)}</nav>
</div></div>
{body}
<footer><div class="wrap">
<span>© 2026 Annebek. Tüm hakları saklıdır.<br><a href="https://www.instagram.com/annebek.app/">Instagram @annebek.app</a> · <a href="mailto:miniktabak.app@gmail.com">miniktabak.app@gmail.com</a> · <a href="tel:+905323899859">0532 389 98 59</a></span>
<span>{' · '.join(f'<a href="{h}">{t}</a>' for h, t, _ in FEATS)} · <a href="uzman-ol.html">Uzman ol</a><br><a href="hakkinda.html">Hakkımızda</a> · <a href="iletisim.html">İletişim ve künye</a> · <a href="iade-iptal.html">Teslimat ve iade şartları</a> · <a href="mesafeli-satis.html">Mesafeli satış sözleşmesi</a> · <a href="on-bilgilendirme.html">Ön bilgilendirme formu</a> · <a href="gizlilik.html">Gizlilik sözleşmesi</a> · <a href="aydinlatma.html">Aydınlatma metni</a> · <a href="kosullar.html">Kullanım koşulları</a></span>
<div class="odeme"><img class="odeme-logo" src="img/odeme-logolari.svg" width="300" height="32" alt="Mastercard, Visa, American Express, Troy" loading="lazy"><small>Aynur Sönmez (Annebek, şahıs işletmesi) · Şahinbey VD 7780311019 · Atatürk Mah. 01069 Nolu Sk. No: 5 İç Kapı No: 6, Şehitkamil / Gaziantep · <a href="tel:+905323899859">0532 389 98 59</a> · <a href="mailto:miniktabak.app@gmail.com">miniktabak.app@gmail.com</a></small></div>
</div></footer>
<script>(function(){{var t=document.getElementById('top'),b=document.getElementById('burger');b.onclick=function(){{var o=t.classList.toggle('open');b.setAttribute('aria-expanded',o)}}}})();</script>
{scripts}
</body></html>
'''

def faq(items):
    return ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items))

def more(skip):
    return '<section class="blk"><div class="wrap"><div class="head"><h2>Diğer özellikler</h2></div><div class="more">' + ''.join(
        f'<a href="{h}">{t}<small>{s}</small></a>' for h, t, s in FEATS if h != skip) + '</div></div></section>'

def rows(items):
    out = []
    for i, (img, alt, tag, h, p, checks) in enumerate(items):
        ch = ('<ul class="checks">' + ''.join(f'<li>{c}</li>' for c in checks) + '</ul>') if checks else ''
        out.append(f'<div class="row{" rev" if i % 2 else ""}"><div class="pic"><img loading="lazy" src="img/{img}" alt="{alt}"></div><div class="txt"><span class="tag">{tag}</span><h3>{h}</h3><p>{p}</p>{ch}</div></div>')
    return '<section class="blk"><div class="wrap rows">' + ''.join(out) + '</div></section>'

def feature(file, name, h1, lead, shot, rowitems, faqs, badge='Ücretsiz'):
    body = f'''<header class="hero"><div class="wrap"><div><div class="crumb"><a href="./">Ana sayfa</a> / <a href="index.html#ozellikler">Özellikler</a> / {name}</div><span class="eyebrow">{badge}</span><h1>{h1}</h1><p class="lead">{lead}</p>{STORES}</div>
<div><img class="ph1" src="img/{shot}" alt="Annebek uygulamasında {name.lower()} ekranı"></div></div></header>
{rows(rowitems)}
<section class="blk band"><div class="wrap"><div class="head"><span class="tag">Sık sorulanlar</span><h2>{name} hakkında</h2></div><div class="faq">{faq(faqs)}</div></div></section>
{more(file)}'''
    plain = re.sub('<[^>]+>', '', h1)
    open(file, 'w', encoding='utf-8').write(page(file, f'{plain} · Annebek', re.sub('<[^>]+>', '', lead)[:155], 'ozellik', body))

feature('bebek-takibi.html', 'Bebek takibi', 'Bebek takibi, <em>tek dokunuşla</em>',
        'Emzirme, biberon, süt sağımı, uyku, bez, ek gıda ve büyüme. Gece yarısı bile tek elle birkaç saniyede kaydedin, Annebek gerisini düzenler ve eşinizle paylaşır.',
        'ekran-02.jpg', [
            ('g-emzirme.jpg', 'Bebeğini emziren anne', 'Emzirme ve biberon', 'Hangi taraf, ne kadar, en son ne zaman',
             'Sayacı başlatın, duraklatın, taraf değiştirin. Biberon ve süt sağımı miktarları günlük toplamlara kendiliğinden eklenir.',
             ['Sağ ve sol sayaç, duraklat ve devam et', 'Biberonda ml, sağımda toplam süt', 'Günlük ve haftalık istatistik']),
            ('hero-uyku.jpg', 'Uyuyan bebek', 'Uyku', 'Uyanık kalma süresi ve sıradaki uyku',
             'Gündüz ve gece uykularını kaydedin, yaşına göre bir sonraki uykunun yaklaşık saatini görün. Uyku sesleri ve ninniler aynı ekranda.', None),
            ('hero-gelisim.jpg', 'Bebeğiyle oynayan anne', 'Büyüme ve gelişim', 'WHO eğrileriyle boy ve kilo',
             'Ölçümleri girin, persentil grafiğinde görün. Ay ay gelişim basamakları ve atak haftaları.', None),
            ('g-prematur.jpg', 'Prematüre bebeğin eli', 'Prematüre ve ikizler', 'Düzeltilmiş yaşa göre takip',
             'Küvöz günleri, sağılan süt ve kanguru kaydı. İkiz ve üçüzler aynı ekranda yan yana.', None),
            ('n-sut.jpg', 'Bebeğinin elini tutan anne', 'Süt stoğu', 'Çözülen sütün ne kadar süresi kaldı?', 'Sağdığınız sütü oda, buzdolabı ya da dondurucu olarak kaydedin. Süresi dolmadan hatırlatma gelir.', None),
            ('n-okul.jpg', 'Sınıfta okul çocuğu', '1-14 yaş', 'Paneller çocuğunuzla büyür', 'Kelime defteri, tuvalet eğitimi, kreş ve okul defteri, okuma günlüğü, harçlık defteri, sınav takvimi ve LGS geri sayımı.', None)],
        [('Bebek takibi ücretli mi?', 'Hayır. Emzirme, uyku, bez, ek gıda ve büyüme takibi ücretsizdir.'),
         ('Eşimle aynı kayıtları görebilir miyiz?', 'Evet. Aile paylaşımıyla iki telefonda aynı defter tutulur.'),
         ('Prematüre bebeğim için düzeltilmiş yaş kullanılıyor mu?', 'Evet. Gelişim ve büyüme düzeltilmiş yaşa göre gösterilir.'),
         ('Telefonu değiştirirsem kayıtlarım kaybolur mu?', 'Ayarlar &gt; Yedekleme bölümünden bulut yedeğini açtıysanız, yeni telefonda hesabınızla giriş yapıp kayıtlarınızı geri yüklersiniz.')])

feature('hamilelik.html', 'Hamilelik', 'Hafta hafta <em>hamilelik</em>',
        'Bebeğinizin bu haftaki boyu ve gelişimi, sizde neler değişiyor, ultrason örnekleri, kilo takibi, hastane çantası ve doğum planı. Hepsi tek uygulamada.',
        'ekran-03.jpg', [
            ('hamile-hero.jpg', 'Karnını tutan hamile kadın', 'Hafta hafta', 'Bebeğinizde ve sizde bu hafta',
             '4. haftadan doğuma kadar her hafta için uzun, anlaşılır yazılar: bebeğin boyu, gelişimi ve sizin bedeninizde olanlar.',
             ['Ultrason örnek görselleri', 'Bebeğin boyu meyve benzetmesiyle', 'Hamile anne grupları']),
            ('hero-tarif.jpg', 'Sağlıklı tabak', 'Beslenme ve kilo', 'Bugünkü tabağım ve kilo takibi',
             'Hamilelikte beslenme önerileri ve dikkat edilecekler. Kilonuzu girin, haftalara göre değişimi görün.', None),
            ('bebegim.jpg', 'Bebeğini kucağında tutan anne', 'Doğuma hazırlık', 'Hastane çantası, doğum planı, bebek isimleri',
             'Hazır hastane çantası listesi, doğum planınız, bebeğinize notlar ve isim önerileri. Doğumdan sonra uygulama bebek takibine geçer.', None),
            ('n-izin.jpg', 'Deftere yazan anne', 'Doğum izni', 'İzin takvimi ve hazır dilekçeler', 'Tahmini doğum tarihinize göre doğum izni, süt izni ve babalık izni tarihleri. İşyerinize vereceğiniz dilekçeyi uygulamada hazırlayın.', None)],
        [('Hamilelik bölümü ücretli mi?', 'Hayır. Hafta hafta rehber, kilo takibi, hastane çantası ve doğum planı ücretsizdir.'),
         ('Doğumdan sonra ne olur?', 'Bebeğiniz doğunca aynı uygulamada bebek takibine geçersiniz, kayıtlarınız kaybolmaz.'),
         ('Bilgiler tıbbi tavsiye yerine geçer mi?', 'Hayır. Annebek tıbbi tavsiye vermez. Sorularınız için doktorunuza danışın, acil durumlarda 112\'yi arayın.')])

feature('tarifler.html', 'Tarifler', '1.100\'den fazla <em>tarif</em>',
        'Ek gıdaya geçişten aile sofrasına. Bebeğinizin yaşına uygun günlük menü, haftalık market listesi ve emziren anneler için tarifler.',
        'ekran-05.jpg', [
            ('hero-tarif.jpg', 'Bebek için hazırlanmış tabak', 'Günün menüsü', 'Bugün ne pişirsem derdine son',
             'Bebeğinizin yaşına göre her gün kahvaltı, öğle ve akşam önerisi. Beğenmediğinizi tek dokunuşla değiştirin.',
             ['Yaşa göre süzülmüş tarifler', 'Haftalık market listesi', 'Favori tariflerim']),
            ('g-emzirme.jpg', 'Emziren anne', 'Anneler için', 'Emziren anne tarifleri ve annelerin tarifleri',
             'Emzirirken beslenmeye uygun tarifler ve Annebek annelerinin paylaştığı tarifler.', None),
            ('n-cocuktarif.jpg', 'Sandviç ve meyveli beslenme çantası', '1 yaştan sonra', 'Ek gıda biter, çocuk tarifleri başlar', 'Püreler kalkar, ev yapımı çocuk tarifleri gelir: köfte, çorba, kahvaltı, ara öğün ve beslenme çantası.', None)],
        [('Tarifler ücretsiz mi?', 'Evet. 1.100\'den fazla tarif, günün menüsü ve market listesi ücretsizdir.'),
         ('Ek gıdaya ne zaman başlanır?', 'Genellikle 6. ay civarında başlanır. Bebeğinize özel karar için doktorunuza danışın.')])

feature('anne-bul.html', 'Anne bul', 'Yakınınızdaki <em>annelerle</em> tanışın',
        'Bebeğinizle aynı yaşta bebeği olan anneler sizi bekliyor. Sohbet edin, park buluşması ayarlayın, şehirdeki etkinliklere birlikte gidin.',
        'ekran-10.jpg', [
            ('bebegim.jpg', 'Bebeğini kucağında tutan anne', 'Güvenli tanışma', 'Konumunuz yaklaşık, adresiniz asla',
             'İlçenizdeki, ilinizdeki ya da tüm Türkiye\'deki anneleri görün. Hamile anneleri ayrıca süzebilirsiniz.',
             ['Konumunuz yaklaşık gösterilir', 'Selfie ile anne doğrulaması', 'Şikâyetler 24 saat içinde incelenir']),
            ('g-sohbet.jpg', 'Telefonuna bakan anne', 'Topluluk', 'Sorun, paylaşın, yalnız hissetmeyin',
             'Yaş gruplarına göre topluluk, Annebek tanışma buluşmaları ve bebek dostu mekânlar.', None)],
        [('Anne bul ücretsiz mi?', 'Evet. Anne bul, topluluk ve buluşmalar ücretsizdir.'),
         ('Adresim görünür mü?', 'Hayır. Konumunuz yalnızca yaklaşık olarak gösterilir.'),
         ('Rahatsız edildiğimde ne yapmalıyım?', 'Profilden şikâyet edin ya da engelleyin. Şikâyetler 24 saat içinde incelenir.')], badge='Ücretsiz')

# Uzman seminerleri: canlı etkinlik listesi (ana sayfadaki betiğin aynısı)
body = f'''<header class="hero"><div class="wrap"><div><div class="crumb"><a href="./">Ana sayfa</a> / Uzman seminerleri</div><span class="eyebrow">Canlı</span><h1>Uzmanlarla <em>canlı buluşmalar</em></h1><p class="lead">Uyku danışmanları, emzirme danışmanları, diyetisyenler, psikologlar ve daha fazlası. Sesli ya da görüntülü seminerlere katılın, sorunuzu yayında sorun.</p>{STORES}</div>
<div class="heroimg"><div class="photo"><img src="img/hero-anne.jpg" alt="Bebeğiyle gülümseyen anne"></div></div></div></header>
<section class="blk band" id="etkinlikler"><div class="wrap"><div class="head"><span class="tag">Yaklaşan etkinlikler</span><h2>Seminer takvimi</h2><p>Yerinizi ayırın, yayın başlamadan bildirim alın.</p></div>
<div class="webind"><b class="yuzde">%10</b><span><b>Web'e özel %10 indirim.</b> Kartla ödeme açıldığında annebek.app'ten alınan seminer biletleri uygulamadaki fiyattan %10 ucuz ve vade farksız 3 taksitli olacak. Çok yakında.</span></div>
<div class="evs" id="ev-list"><div class="evempty" style="grid-column:1/-1">Etkinlikler yükleniyor…</div></div></div></section>
<section class="blk"><div class="wrap"><div class="head"><span class="tag">Nasıl katılırım</span><h2>3 adımda seminere katılın</h2></div><div class="steps">
<div class="step"><b class="n">1</b><h3>Etkinliği seçin</h3><p>Yukarıdaki listeden ya da uygulamada alttaki Seminer bölümünden.</p></div>
<div class="step"><b class="n">2</b><h3>Yerinizi ayırın</h3><p>Ücretsiz etkinliklerde tek dokunuş, ücretli olanlarda bilet.</p></div>
<div class="step"><b class="n">3</b><h3>Yayına katılın</h3><p>Başlamadan önce bildirim gelir, sorunuzu yayında yazın.</p></div>
</div></div></section>
{more('uzman-seminerleri.html')}'''
open('uzman-seminerleri.html', 'w', encoding='utf-8').write(page('uzman-seminerleri.html', 'Uzman seminerleri ve canlı soru-cevap · Annebek',
    'Annebek uzmanlarıyla sesli ve görüntülü seminerler. Yaklaşan etkinlikler ve seminer takvimi.', 'seminer', body,
    scripts='<script src="ayar.js"></script>\n' + EVSCRIPT))

# Uzman ol
cards = [('Seminerler', 'Sesli ya da görüntülü seminer açın. Kayıt ve hatırlatma bildirimleri Annebek\'te.'),
         ('Soru-cevap', 'Annelerin yazılı sorularını yanıtlayın, topluluktaki sorulara uzman olarak cevap verin.'),
         ('Uzman aboneliği', 'Sizi takip eden anneler abonelikle etkinliklerinize otomatik yer alır.'),
         ('Kendi sayfanız', 'Fotoğrafınız, tanıtımınız ve seminerleriniz annebek.app\'te. Instagram\'da paylaşabileceğiniz bir bağlantı.'),
         ('Davet kodunuz', 'Size özel davet kodu ve bağlantı. Instagram\'da paylaşın, anneler sizi Annebek\'te kolayca bulsun.'),
         ('Yazı onayı', 'Uygulamadaki rehber yazılardan birini onaylayın, yazıda adınız görünsün.')]
body = f'''<header class="hero"><div class="wrap"><div><span class="eyebrow">Uzmanlar için</span><h1>Bilginizi <em>annelerle</em> buluşturun</h1><p class="lead">Seminer düzenleyin, annelerin sorularını yanıtlayın, yazılarınızla görünür olun. Başvuru ücretsizdir. Diplomanız doğrulandıktan sonra profiliniz uygulamada ve annebek.app\'te yayına girer.</p>
<div class="stores"><a class="store" style="background:var(--pri)" href="indir.html"><span><small>Uygulamayı indirin</small><b>Uzman olarak başvurun</b></span></a><a class="store soon" href="#bilgi"><span><small>Sorularınız mı var?</small><b>Bize ulaşın</b></span></a></div></div>
<div class="heroimg"><div class="photo"><img src="img/g-sohbet.jpg" alt="Bebeğinin yanında telefonuna bakan anne" style="object-position:center 35%"></div></div></div></header>
<section class="blk"><div class="wrap"><div class="head"><span class="tag">Neler yapabilirsiniz</span><h2>Annebek\'te uzman olmak</h2></div>
<div class="grid3">{''.join(f'<div class="feat"><div><h3>{h}</h3><p>{p}</p></div></div>' for h, p in cards)}</div>
<div class="note2"><b>Sağlık meslekleri:</b> Hekim, ebe, hemşire ve eczacılar için birebir görüşme kapalıdır. Seminer, soru-cevap ve yazı onayı açıktır.</div></div></section>
<section class="blk band"><div class="wrap"><div class="head"><span class="tag">Başvuru</span><h2>3 adımda uzman olun</h2></div><div class="steps">
<div class="step"><b class="n">1</b><h3>Uygulamayı indirin</h3><p>Açılışta "Uzmanım" seçeneğine dokunun.</p></div>
<div class="step"><b class="n">2</b><h3>Bilgilerinizi girin</h3><p>Alanınız, kısa tanıtımınız, fotoğrafınız ve diplomanız (en fazla 5 belge).</p></div>
<div class="step"><b class="n">3</b><h3>Onaydan sonra yayında</h3><p>Diplomanız doğrulanınca profiliniz ve davet kodunuz açılır.</p></div>
</div></div></section>
<section class="blk" id="bilgisayar"><div class="wrap"><div class="head"><span class="tag">Bilgisayardan</span><h2>Seminerinizi bilgisayardan da yönetin</h2><p>Uzman paneliniz annebek.app'te de açık. Yayını bilgisayardan başlatmak ekran paylaşımı ve görüntü için daha rahattır.</p></div><div class="steps">
<div class="step"><b class="n">1</b><h3>annebek.app/hesap</h3><p>Bilgisayarınızda Chrome ile <a href="hesap/">annebek.app/hesap</a> adresini açın, "Uzman olarak devam et"e tıklayın.</p></div>
<div class="step"><b class="n">2</b><h3>Giriş yapın</h3><p>Uygulamadaki uzman e-postanız ve şifrenizle "Giriş yap". Panel, seminerler ve sorular uygulamayla aynıdır.</p></div>
<div class="step"><b class="n">3</b><h3>Yayını açın</h3><p>Etkinlikler &gt; Etkinliklerim'de seminerinize "Yayını aç" deyin; Google Meet yeni sekmede açılır. Başlamadan 5 dakika önce girin, toplantıyı Annebek ekibi yönetir.</p></div>
</div><div class="note2"><b>Ekranınızı paylaşın:</b> Google Meet'te alttaki ekran paylaşma düğmesine basın, bir sekmeyi, pencereyi ya da tüm ekranı seçin. Anneler paylaştığınız sunumu ya da ekranı görür; sesli seminerde de çalışır. Paylaşımı aynı düğmeyle durdurursunuz.</div><div style="text-align:center;margin-top:22px"><a class="store" style="background:var(--pri);display:inline-flex" href="hesap/"><span><small>Bilgisayardan</small><b>Uzman paneline gir</b></span></a></div></div></section>
<section class="blk" id="bilgi"><div class="wrap"><div class="contact"><h2>Detaylı bilgi için bize ulaşın</h2><p>Çalışma şekli, seminerler ve iş birliği hakkındaki sorularınızı yanıtlayalım.</p>
<div class="ways"><a href="mailto:miniktabak.app@gmail.com?subject=Annebek%20uzman%20bilgi">miniktabak.app@gmail.com</a><a class="alt" href="tel:+905323899859">0532 389 98 59</a></div></div></div></section>
<section class="blk band" id="uzmanlar-serit" style="display:none"><div class="wrap"><div class="head"><h2>Annebek uzmanları</h2></div><div class="strip" id="strip"></div></div></section>'''
strip_js = '''<script src="ayar.js"></script>
<script src="uzman-ortak.js"></script>
<script>(function(){var A=window.ANNEBEK||{},U=window.AnnebekUzman;if(!A.url||!A.key)return;
fetch(A.url+'/rest/v1/rpc/web_experts',{method:'POST',headers:{apikey:A.key,Authorization:'Bearer '+A.key,'Content-Type':'application/json'},body:'{}'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(l){
if(!l||!l.length)return;document.getElementById('strip').innerHTML=l.map(function(e){return '<a href="uzman.html?u='+encodeURIComponent(e.id)+'"><img loading="lazy" src="'+U.esc(U.foto(e.photo_path))+'" alt="'+U.esc(e.full_name)+'"><b>'+U.esc(e.full_name)+'</b><small>'+U.esc(U.alan(e))+'</small></a>'}).join('');
document.getElementById('uzmanlar-serit').style.display='block'}).catch(function(){})})();</script>'''
open('uzman-ol.html', 'w', encoding='utf-8').write(page('uzman-ol.html', 'Annebek\'te uzman olun · Annebek',
    'Uyku danışmanı, diyetisyen, emzirme danışmanı, psikolog ve diğer uzmanlar: Annebek\'te seminer düzenleyin, annelerin sorularını yanıtlayın. Başvuru ücretsiz.',
    'uzmanol', body, scripts=strip_js))
# Seminer sayfası: seminer.html?e=<etkinlik> (09.12.2026). İçerik seminer.js ile sunucudan gelir.
body = '''<div class="band10" id="band" hidden>Web'e özel %10 indirim · Kartınla öde, vade farksız 3 taksit</div>
<main class="wrap sem" id="sem"><div class="semload">Seminer yükleniyor…</div></main>
<div class="girisbg" id="giris" hidden><div class="giris" role="dialog" aria-modal="true" aria-labelledby="gtitle"><button class="kapat" id="gkapat" type="button" aria-label="Kapat">&times;</button>
<h2 id="gtitle">Giriş yapın ya da hesap açın</h2><p id="gtext"></p>
<form id="gform1"><input type="email" id="gmail" required autocomplete="email" placeholder="ornek@eposta.com"><button class="bbtn">Kod gönder</button></form>
<form id="gform2" hidden><input id="gkod" inputmode="numeric" autocomplete="one-time-code" maxlength="10" placeholder="Giriş kodu"><button class="bbtn">Giriş yap</button><button type="button" class="lnk" id="gdon">E-postayı değiştir</button></form>
<p class="gerr" id="gerr"></p><p class="fine">Hesabınız yoksa önce Annebek uygulamasından üye olun. Bilet, uygulamada girdiğiniz hesaba tanımlanır.</p></div></div>'''
open('seminer.html', 'w', encoding='utf-8').write(page('seminer.html', 'Seminer · Annebek',
    'Annebek uzman semineri: tarih, saat, konu ve bilet. Yayın Annebek uygulamasında.', 'seminer', body,
    scripts='<script src="ayar.js"></script>\n<script src="uzman-ortak.js"></script>\n<script src="seminer.js"></script>'))
print('ok')
# Sık sorulanlar sayfası, FAQPage yapılandırılmış verisi ve alt bilgi bağlantısı (yapay zekâ önerileri için)
import runpy; runpy.run_path(os.path.join('kaynak', 'yapay_zeka.py'))
