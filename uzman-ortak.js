// Site uzman yardımcıları (ana sayfa + uzman.html). Alan adları uygulamadaki EXPERT_KINDS ile aynı (src/community/types.ts).
window.AnnebekUzman=(function(){
  var L={cocuk_doktoru:'Çocuk doktoru',kadin_dogum:'Kadın doğum uzmanı',yenidogan:'Yenidoğan uzmanı',aile_hekimi:'Aile hekimi',doktor:'Hekim (diğer uzmanlık)',diyetisyen:'Diyetisyen',ebe:'Ebe',hemsire:'Hemşire',psikolog:'Psikolog',fizyoterapist:'Fizyoterapist',ergoterapist:'Çocuk ergoterapisti',cocuk_psikiyatri:'Çocuk psikiyatristi',cocuk_dis:'Çocuk diş hekimi',odyolog:'Odyolog',ozel_egitim:'Özel eğitim öğretmeni',okul_oncesi:'Okul öncesi öğretmeni',oyun_terapisti:'Oyun terapisti',montessori:'Montessori eğitmeni',aile_danismani:'Aile danışmanı',ebeveyn_kocu:'Ebeveyn koçu',bebek_masaji:'Bebek masajı eğitmeni',doula:'Doula / doğum koçu',dil_konusma:'Dil ve konuşma terapisti',eczaci:'Eczacı',emzirme:'Emzirme danışmanı',pedagog:'Pedagog',psikolojik_danisman:'Psikolojik danışman',cocuk_gelisim:'Çocuk gelişimci',pilates:'Gebe pilatesi / yoga eğitmeni',gida:'Gıda mühendisi',uyku:'Uyku danışmanı',avukat:'Avukat'};
  function esc(t){return String(t==null?'':t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function alan(e){var k=e.kind==='diger'?(e.custom_kind||'Uzman'):(L[e.kind]||e.kind);return k}
  function foto(p){var A=window.ANNEBEK||{};return p?A.url+'/storage/v1/object/public/ilan-fotolari/'+String(p).split('/').map(encodeURIComponent).join('/'):'img/ikon.png'}
  return {esc:esc,alan:alan,foto:foto,etiket:function(k){return L[k]||k}};
})();
