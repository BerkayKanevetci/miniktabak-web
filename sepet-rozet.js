// Sepetim (sağ üst köşe). Sepette seminer bileti varsa adedi rozet olarak yazar. Kayıt yalnız bu tarayıcıda (localStorage).
// Bir siparişte tek seminer bileti ödenir (ödeme sunucusu seminer başına sipariş açar); farklı bir seminer eklenince sepetteki değişir.
window.AnnebekSepet = (function () {
  var K = 'annebek-sepet';
  function liste() { try { var l = JSON.parse(localStorage.getItem(K) || '[]'); return Array.isArray(l) ? l.filter(function (x) { return /^[0-9a-f-]{36}$/i.test(x); }) : []; } catch (x) { return []; } }
  function kaydet(l) { try { localStorage.setItem(K, JSON.stringify(l)); } catch (x) {} rozet(); }
  function rozet() {
    var n = liste().length;
    Array.prototype.forEach.call(document.querySelectorAll('.sepetsay'), function (b) { b.textContent = n; b.hidden = !n; });
    Array.prototype.forEach.call(document.querySelectorAll('.sepetbtn'), function (a) { a.setAttribute('aria-label', n ? 'Sepetim, ' + n + ' ürün' : 'Sepetim, boş'); });
  }
  window.addEventListener('storage', function (e) { if (e.key === K) rozet(); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', rozet); else rozet();
  return {
    liste: liste,
    ekle: function (id) { var eski = liste(); kaydet([id]); return eski.length && eski[0] !== id ? eski[0] : null; },
    sil: function (id) { kaydet(liste().filter(function (x) { return x !== id; })); },
    bosalt: function () { kaydet([]); }
  };
})();
