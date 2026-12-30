/* Yılbaşı görünümü (30.12.2026): ışıklar, çamlar, kızakta Noel Baba, bereli logo ve yağan kar.
   Her yıl 30 Aralık - 2 Ocak arasında (Türkiye saati) kendiliğinden görünür, öbür günlerde hiçbir şey yapmaz.
   Çizimler uygulamadaki yılbaşı süsüyle aynıdır. Dokunuşu engellemez. Deneme: adrese ?yilbasi=1 (aç) ya da ?yilbasi=0 (kapat).
   data-yalniz-kar: yalnız kar yağar (annebek.app/hesap kendi süsünü zaten taşır). */
(function () {
  if (window.__yilbasi) return;
  window.__yilbasi = 1;
  var betik = document.currentScript, yalnizKar = !!(betik && betik.hasAttribute('data-yalniz-kar'));
  var dene = /[?&]yilbasi=([01])/.exec(location.search);
  var gun = new Date(Date.now() + 108e5).toISOString().slice(5, 10);
  if (dene ? dene[1] === '0' : ['12-30', '12-31', '01-01', '01-02'].indexOf(gun) < 0) return;

  var sade = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  var koyuMu = function () {
    var r = (getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g) || [255, 255, 255]).map(Number);
    return r[3] !== 0 && r[0] + r[1] + r[2] < 300;
  };

  /* ---- çizimler ---- */
  function cam(x, b, h) {
    var w = h * 0.36, y = function (n) { return n.toFixed(1); };
    var k = function (a, g, u) { return 'M' + y(x) + ' ' + y(b - u) + 'L' + y(x + w * g) + ' ' + y(b - a) + 'L' + y(x - w * g) + ' ' + y(b - a) + 'Z'; };
    return k(h * 0.1, 1, h * 0.62) + k(h * 0.34, 0.8, h * 0.82) + k(h * 0.58, 0.58, h);
  }
  function nokta(x, y, r) { return 'M' + (x - r).toFixed(1) + ' ' + y.toFixed(1) + 'a' + r + ' ' + r + ' 0 1 0 ' + r * 2 + ' 0a' + r + ' ' + r + ' 0 1 0 ' + -r * 2 + ' 0Z'; }
  function svg(w, h, ic) { return '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '">' + ic + '</svg>'; }

  function isiklar(w, koyu) {
    var n = Math.max(4, Math.round(w / 78)), a = w / n, ip = 'M0 1', l = ['', '', '', ''], s = 0, i;
    for (i = 0; i < n; i++) {
      ip += 'Q' + ((i + 0.5) * a).toFixed(1) + ' 9 ' + ((i + 1) * a).toFixed(1) + ' 1';
      [0.14, 0.38, 0.62, 0.86].forEach(function (t) { l[s++ % 4] += nokta((i + t) * a, 1 + 16 * t * (1 - t) + 2.2, 2.7); });
    }
    return '<path d="' + ip + '" fill="none" stroke="' + (koyu ? '#7C7090' : '#6B8577') + '" stroke-width="1.2"/><path d="' + l.join('') + '" fill="none" stroke="#FFE27A" stroke-width="' + (koyu ? 4 : 3) + '" opacity=".4"/>' +
      ['#E0384A', '#F2C94C', '#8B5CF6', '#16A36A'].map(function (r, j) { return '<path class="yb-i yb-i' + j + '" d="' + l[j] + '" fill="' + r + '"/>'; }).join('');
  }
  function agaclar(w, dip, olcek, ara, bos, koyu) {
    var arka = '', on = '', sus = ['', ''], b, x, i, boy = [26, 36, 22, 32, 28, 37, 24];
    for (i = 0, x = 6; x < w + 10; i++, x += ara) {
      if (bos && x > bos[0] && x < bos[1]) continue;
      b = boy[i % 7] * olcek;
      if (i % 2) arka += cam(x, dip, b); else {
        on += cam(x, dip, b);
        [[-0.16, 0.2], [0.14, 0.42], [-0.04, 0.66]].forEach(function (d, j) { sus[(i / 2 + j) % 2] += nokta(x + d[0] * b, dip - d[1] * b, 1.7 * Math.min(olcek, 1.4)); });
      }
    }
    return '<path d="' + arka + '" fill="' + (koyu ? '#20382F' : '#DCEDE3') + '"/><path d="' + on + '" fill="' + (koyu ? '#2A4A3C' : '#C3DFCF') + '"/><path d="' + sus[0] + '" fill="' + (koyu ? '#E5C64A' : '#E3B93A') + '"/><path d="' + sus[1] + '" fill="' + (koyu ? '#C9BEDD' : '#FFFFFF') + '"/>';
  }
  function geyik(x, y, o, koyu) {
    var r = koyu ? '#B08D70' : '#9A6B4B';
    return '<g transform="translate(' + x + ' ' + y + ') scale(' + -o + ' ' + o + ') translate(-14 -22)"><path d="M5 13Q5 10 9 10H16Q18 10 19 7.5L20 5.5Q21 4 23 4.6L26 6.2Q26.8 7 25.8 7.6L22.6 8L20.5 13Q19.5 15.6 17 15.6H8Q5 15.6 5 13Z" fill="' + r + '"/><path d="M5.4 11L3.4 9.4M7 15V22M9.6 15V22M15.4 15V22M18 15V22M21 4.6Q20 2.4 17.6 1.6M20 3L20.6 0.4M22 4.4Q23 2 22.6 0M22.9 2L25 0.8" fill="none" stroke="' + r + '" stroke-width="1.3" stroke-linecap="round"/><path d="M18.6 8.6L21.8 9.9" stroke="#E3B93A" stroke-width="1.8" stroke-linecap="round"/></g>';
  }
  function kizak(x, y, o, koyu) {
    var kir = koyu ? '#E4576A' : '#D8344A', kurk = koyu ? '#FFFFFF' : '#D9CFE6';
    return '<g transform="translate(' + x + ' ' + y + ') scale(' + -o + ' ' + o + ') translate(-15 -30)"><path d="M1.5 17Q-0.5 11 4 9Q6 7.5 7.5 9.5Q10 12 9 19H2.5Z" fill="#B78A5E"/><path d="M9 21Q8.5 13 14.5 12.4Q21 13 20.6 21Z" fill="' + kir + '"/><path d="M14.8 13V21" stroke="#FFF" stroke-width="1.8"/><circle cx="15" cy="9" r="4.1" fill="#FBD9C6"/><path d="M11 9.6Q11.4 15.4 15.2 15.4Q19 15.4 19.2 9.6Q15.2 12 11 9.6Z" fill="#FFF"/><circle cx="14.6" cy="8.4" r=".6" fill="#2B2240"/><circle cx="17.2" cy="8.4" r=".6" fill="#2B2240"/><path d="M10.4 6.4Q10.2 1 15 .6Q19.4 1 19.6 6.4ZM15 .6L11 4.4L7.6 3.6Q10-.2 15 .6Z" fill="' + kir + '"/><rect x="10" y="5.2" width="10" height="2.3" rx="1.15" fill="' + kurk + '"/><circle cx="8" cy="3.8" r="1.8" fill="' + kurk + '"/><path d="M1 16.5Q1 24.5 7 25H21Q27 25 28 18.5Q28.2 16.6 26.4 17Q24 19.6 20 19H7Q3.6 19 3 16.5Q1.8 15 1 16.5Z" fill="' + (koyu ? '#9A6BF8' : '#7C4DE0') + '"/><path d="M7.5 25V28.6M20.5 25V28.6M2.5 28.8H24Q28.6 28.8 29 24.8" fill="none" stroke="#E3B93A" stroke-width="1.5" stroke-linecap="round"/></g>';
  }
  function tepe(w, h, kar, koyu) {
    var n = Math.max(3, Math.round(w / 160)), p = '', i;
    for (i = 0; i < n; i++) p += 'Q' + ((i + 0.5) * w / n).toFixed(1) + ' ' + (h - kar - (i % 2 ? 9 : 5)) + ' ' + ((i + 1) * w / n).toFixed(1) + ' ' + (h - kar);
    return '<defs><linearGradient id="ybk" x2="0" y2="1"><stop offset=".3" stop-color="' + (koyu ? '#3A3148' : '#FFF') + '"/><stop offset="1" stop-color="' + (koyu ? '#3A3148' : '#FFF') + '" stop-opacity="0"/></linearGradient></defs><path d="M0 ' + h + 'V' + (h - kar) + p + 'V' + h + 'Z" fill="url(#ybk)"/><path d="M0 ' + (h - kar) + p + '" fill="none" stroke="' + (koyu ? '#4A4159' : '#CFE0EE') + '" stroke-width="1.4"/>';
  }
  /* Üst çubuk: ışıklar ve çamlar */
  function ust(w, h, koyu) { return svg(w, h, agaclar(w, h - 3, h / 62, 27, null, koyu) + '<path d="M0 ' + h + 'V' + (h - 3) + 'Q' + w * 0.25 + ' ' + (h - 7) + ' ' + w * 0.5 + ' ' + (h - 3) + 'T' + w + ' ' + (h - 3) + 'V' + h + 'Z" fill="' + (koyu ? '#4A4159' : '#FFF') + '"/>' + isiklar(w, koyu)); }
  /* Karlı yol: iki geyik ve kızakta Noel Baba */
  function yol(w, h, koyu) {
    var o = w > 700 ? 2.1 : 1.65, kar = 20, y = h - kar - 2, kx = Math.round(w > 700 ? w * 0.62 : w - 48 * 1.1), g2 = Math.round(kx - 40 * o), g1 = Math.round(g2 - 27 * o);
    return svg(w, h, agaclar(w, h - kar + 4, w > 700 ? 1.9 : 1.45, w > 700 ? 48 : 38, [g1 - 20 * o, kx + 21 * o], koyu) + tepe(w, h, kar, koyu) +
      '<path d="M' + (g1 - 5 * o) + ' ' + (y - 13 * o) + 'Q' + (g1 + kx) / 2 + ' ' + (y - 5 * o) + ' ' + (kx - 11 * o) + ' ' + (y - 11 * o) + '" fill="none" stroke="#E3B93A" stroke-width="1.3"/>' + geyik(g1, y, o, koyu) + geyik(g2, y, o, koyu) + kizak(kx, y + 1, o, koyu));
  }

  /* ---- yerleştirme ---- */
  var parcalar = [], az = /\/sepet/.test(location.pathname); /* sözleşme ve ödeme sayfalarında kar seyrek ve soluktur, yazı rahat okunur */
  function ciz(e, tur) {
    var w = Math.round(e.clientWidth), h = e.clientHeight, k = koyuMu();
    if (!w || (e._w === w && e._k === k)) return;
    e._w = w; e._k = k;
    e.firstChild.innerHTML = tur(w, h, k);
  }
  function parca(sinif, tur, ek) {
    var e = document.createElement('div');
    e.className = sinif; e.setAttribute('aria-hidden', 'true'); e.innerHTML = '<div></div>' + (ek || '');
    parcalar.push([e, tur]);
    return e;
  }
  function yenile() { parcalar.forEach(function (p) { ciz(p[0], p[1]); }); }

  function bas() {
    var t = document.getElementById('top') || document.querySelector('body>.top'), e;
    if (t && !t._yb) {
      t._yb = 1; t.style.isolation = 'isolate'; if (getComputedStyle(t).position === 'static') t.style.position = 'relative';
      e = parca('yb-ust', ust); t.insertBefore(e, t.firstChild); ciz(e, ust);
      if (betik && betik.hasAttribute('data-karsilama')) {
        e = parca('yb-yol yb-karsila', yol, '<b>Mutlu yıllar</b>'); e.removeAttribute('aria-hidden');
        t.parentNode.insertBefore(e, t.nextSibling); ciz(e, yol);
      }
    }
  }
  function son() {
    bas();
    var b = document.body, e, alt;
    if (!document.querySelector('.yb-ust')) { 
      e = parca('yb-ust', ust);
      var ad = document.querySelector('main .logo,main>header b,main>h1');
      e.style.height = Math.max(54, Math.min(92, ad ? Math.round(ad.getBoundingClientRect().bottom + scrollY + 9) : 62)) + 'px';
      az = 1; b.insertBefore(e, b.firstChild); }
    alt = document.querySelector('body>footer') || document.querySelector('.yf');
    e = parca('yb-yol yb-alt', yol);
    if (/flex|grid/.test(getComputedStyle(b).display)) { e.className += ' yb-dip'; b.appendChild(e); }
    else if (alt && alt.parentNode === b) b.insertBefore(e, alt); else b.appendChild(e);
    Array.prototype.forEach.call(document.querySelectorAll('img,link[rel="icon"]'), function (i) {
      var a = i.tagName === 'LINK' ? 'href' : 'src';
      if (/img\/ikon/.test(i.getAttribute(a) || '')) { if (a === 'href') i.type = 'image/svg+xml'; i.setAttribute(a, '/img/ikon-yilbasi.svg'); }
    });
    yenile();
    var z; addEventListener('resize', function () { clearTimeout(z); z = setTimeout(yenile, 150); });
    if (window.matchMedia) { var m = matchMedia('(prefers-color-scheme:dark)'); if (m.addEventListener) m.addEventListener('change', function () { setTimeout(yenile, 50); }); }
  }

  /* ---- kar ---- */
  function kar() {
    var c = document.createElement('canvas'), x = c.getContext('2d');
    if (!x) return;
    c.className = 'yb-kar'; c.setAttribute('aria-hidden', 'true');
    document.body.appendChild(c);
    var o = Math.min(window.devicePixelRatio || 1, 2), W, H, T = [], resim = {}, once = 0, no = 0;
    /* Tane bir kez çizilir, her karede yalnız yeri değişir */
    function tane(tur, r) {
      var k = tur + r;
      if (resim[k]) return resim[k];
      var s = document.createElement('canvas'), b = Math.ceil((r * 2 + 4) * o), g = s.getContext('2d'), i;
      s.width = s.height = b; g.scale(o, o); g.translate(b / o / 2, b / o / 2);
      if (tur) {
        g.lineCap = 'round';
        [['rgba(120,150,195,.55)', 2.4], ['#FFFFFF', 1.2]].forEach(function (p) {
          g.strokeStyle = p[0]; g.lineWidth = p[1]; g.beginPath();
          for (i = 0; i < 6; i++) { g.save(); g.rotate(i * Math.PI / 3); g.moveTo(0, 0); g.lineTo(0, -r); g.moveTo(0, -r * .55); g.lineTo(r * .3, -r * .82); g.moveTo(0, -r * .55); g.lineTo(-r * .3, -r * .82); g.restore(); }
          g.stroke();
        });
      } else {
        g.beginPath(); g.arc(0, 0, r, 0, 7); g.fillStyle = '#FFF'; g.fill(); g.lineWidth = .9; g.strokeStyle = 'rgba(125,158,205,.6)'; g.stroke();
      }
      return (resim[k] = s);
    }
    function yeni(ilk) {
      var buyuk = Math.random() < .32, r = buyuk ? 5 + Math.floor(Math.random() * 4) : 2 + Math.floor(Math.random() * 3);
      return { x: Math.random() * W, y: ilk ? Math.random() * H : -20, r: r, s: tane(buyuk ? 1 : 0, r), v: 16 + r * 5 + Math.random() * 14, g: 8 + Math.random() * 18, f: Math.random() * 7, d: Math.random() * 7, dv: (Math.random() - .5) * .8, a: (.6 + Math.random() * .35) * (az || yalnizKar ? .65 : 1) };
    }
    function boyut() {
      var w = document.documentElement.clientWidth, h = window.innerHeight;
      if (w === W && Math.abs(h - H) < 130 && h <= H) return; /* telefonda adres çubuğu gizlenince yeniden kurulmaz */
      W = w; H = h; c.width = W * o; c.height = H * o; c.style.width = W + 'px'; c.style.height = H + 'px';
      var n = Math.round(Math.min(80, 22 + W * H / 22000) * (az || yalnizKar ? .5 : 1));
      while (T.length < n) T.push(yeni(1));
      T.length = n;
      ciz1(0);
    }
    function ciz1(dt) {
      x.setTransform(o, 0, 0, o, 0, 0); x.clearRect(0, 0, W, H);
      for (var i = 0; i < T.length; i++) {
        var t = T[i], b = t.s.width / o;
        t.y += t.v * dt; t.f += dt * .8; t.d += t.dv * dt;
        if (t.y > H + 12) t = T[i] = yeni(0);
        var px = t.x + Math.sin(t.f) * t.g, cs = Math.cos(t.d) * o, sn = Math.sin(t.d) * o;
        x.globalAlpha = t.a;
        x.setTransform(cs, sn, -sn, cs, px * o, t.y * o);
        x.drawImage(t.s, -b / 2, -b / 2, b, b);
      }
    }
    function kare(z) {
      no = requestAnimationFrame(kare);
      if (z - once < 30) return; /* saniyede en çok 30 kare: eski telefonu yormaz */
      ciz1(Math.min(.1, (z - once) / 1000)); once = z;
    }
    boyut(); addEventListener('resize', boyut);
    if (sade) return; /* "Hareketi azalt" açıksa taneler durur */
    var ac = function () { cancelAnimationFrame(no); if (!document.hidden) { once = performance.now(); no = requestAnimationFrame(kare); } };
    document.addEventListener('visibilitychange', ac); ac();
  }

  var st = document.createElement('style');
  st.textContent = '.yb-kar{position:fixed;left:0;top:0;pointer-events:none;z-index:2147483000}' +
    '.yb-ust{position:absolute;left:0;right:0;top:0;height:70px;overflow:hidden;pointer-events:none;z-index:-1}' +
    '.yb-ust svg,.yb-yol svg{display:block}.yb-ust>div,.yb-yol>div{position:absolute;inset:0}' +
    '.yb-yol{position:relative;height:104px;overflow:hidden;pointer-events:none;width:100%}.yb-alt{margin-top:28px}.yb-dip{position:fixed;left:0;right:0;bottom:0;margin:0;z-index:-1}' +
    '.yb-karsila b{position:absolute;left:max(20px,calc(50% - 560px));top:20px;font:italic 500 25px/1.1 var(--hf,Georgia,serif);color:var(--pri,#D63C78);letter-spacing:-.01em}' +
    '@media(max-width:359px){.yb-karsila b{font-size:20px;top:13px}}' +
    '@media(min-width:701px){.yb-yol{height:132px}.yb-karsila b{font-size:36px;top:30px}}' +
    '@media(prefers-reduced-motion:no-preference){.yb-i{animation:yb 2.8s ease-in-out infinite}.yb-i1{animation-delay:-.7s}.yb-i2{animation-delay:-1.4s}.yb-i3{animation-delay:-2.1s}@keyframes yb{50%{opacity:.45}}}' +
    '@media print{.yb-kar,.yb-ust,.yb-yol{display:none}}';
  document.head.appendChild(st);
  if (!yalnizKar) bas();
  var hazir = function () { if (!yalnizKar) son(); kar(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', hazir); else hazir();
})();
