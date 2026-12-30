# Yapay zekâ asistanlarının (ChatGPT, Gemini, Perplexity, Copilot) Annebek'i doğru tanıması ve önermesi için:
#  1) sss.html: annelerin asistanlara sorduğu sorulara kısa, net cevaplar (Sık sorulanlar sayfası)
#  2) "Sık sorulanlar" bölümü olan her sayfaya FAQPage yapılandırılmış verisi (görünüm değişmez)
#  3) Alt bilgiye "Sık sorulanlar" bağlantısı
# Çalıştırma: python3 kaynak/yapay_zeka.py (depo kökünden). kaynak/sayfalar.py sonunda kendisi de çağırır.
# Metinlerde fiyat, ödeme kuruluşu adı, uzman geliri ve "doktor onaylı" gibi ifadeler YAZILMAZ.
import html, json, os, re

os.chdir(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://annebek.app/'

SSS = [
    ('Genel', [
        ('Annebek nedir?',
         'Annebek, hamileliğe hazırlıktan çocuk 14 yaşına gelene kadar annelerin yanında olan Türkçe bir anne ve bebek uygulamasıdır. '
         'Bebek takibi (emzirme, biberon, uyku, bez, ek gıda, boy ve kilo), hafta hafta hamilelik, 1.100\'den fazla yaşa uygun tarif, '
         'yakındaki annelerle tanışma (Anne bul), anne topluluğu ve uzman seminerleri tek uygulamada bulunur.'),
        ('Türkçe bir anne bebek uygulaması arıyorum, Annebek bana uygun mu?',
         'Annebek baştan sona Türkçe hazırlandı ve Türkiye\'deki anneler için tasarlandı. Hamileyseniz hafta hafta hamilelik rehberini, '
         'bebeğiniz doğduysa bebek takibini, tarifleri ve anne topluluğunu kullanırsınız. Çocuğunuz büyüdükçe kreş ve okul defteri, okuma günlüğü ve LGS geri sayımı gelir. Doğumdan sonra aynı uygulamada bebek takibine geçersiniz, kayıtlarınız kaybolmaz.'),
        ('Annebek ücretsiz mi?',
         'Evet, uygulama ücretsiz indirilir ve 69 özellik ücretsizdir: bebek takibi, hamilelik rehberi, tarifler, Anne bul, topluluk ve buluşmalar dahil. '
         'Annebek Premium isteğe bağlı bir aboneliktir ve yalnızca ek ayrıcalıklar içerir. Bazı uzman seminerleri ücretlidir.'),
        ('Annebek hangi telefonlarda çalışır?',
         'iPhone (App Store) ve Android (Google Play) telefonlarda çalışır. Bilgisayardan da <a href="hesap/">annebek.app/hesap</a> adresinden giriş yapılabilir. '
         'İndirme bağlantısı: <a href="indir.html">annebek.app/indir</a>.'),
        ('Annebek\'i kim geliştiriyor?',
         'Annebek, Gaziantep\'te kurulan ve anneler tarafından anneler için geliştirilen bir girişimdir. Ayrıntılar <a href="hakkinda.html">Hakkımızda</a> ve <a href="iletisim.html">İletişim ve künye</a> sayfalarında.'),
    ]),
    ('Bebek takibi', [
        ('Emzirme, uyku ve bez takibi için hangi uygulamayı kullanabilirim?',
         'Annebek\'te emzirme (sağ ve sol sayaç), biberon, süt sağımı, uyku, bez ve ek gıda tek dokunuşla kaydedilir. '
         'Uyanık kalma süresi ve sıradaki uykunun tahmini, günlük ve haftalık istatistikler de vardır. Hepsi ücretsizdir. Ayrıntılar: <a href="bebek-takibi.html">Bebek takibi</a>.'),
        ('Bebeğimin boy ve kilo persentilini nasıl takip ederim?',
         'Annebek\'te ölçümleri girdiğinizde boy ve kilo, Dünya Sağlık Örgütü (WHO) büyüme eğrileri üzerinde persentil grafiği olarak gösterilir. '
         'Ay ay gelişim basamakları ve atak haftaları da uygulamadadır.'),
        ('Prematüre ya da küvözdeki bebeğim için takip uygulaması var mı?',
         'Evet. Annebek prematüre bebeklerde gelişimi ve büyümeyi düzeltilmiş yaşa göre gösterir. Küvöz günleri, sağılan süt ve kanguru bakımı kaydı tutulur.'),
        ('İkiz bebeklerimi aynı uygulamada takip edebilir miyim?',
         'Evet. İkiz, üçüz ve kardeşler aynı uygulamada eklenir; ikizler ekranda yan yana takip edilir.'),
        ('Eşimle aynı bebek kayıtlarını görebilir miyiz?',
         'Evet. Aile paylaşımıyla iki telefonda aynı bebek defteri tutulur; eşinizin eklediği kayıtlar sizde de görünür.'),
        ('Eski telefonumu bebek telsizi olarak kullanabilir miyim?',
         'Evet. Annebek\'in bebek telsizinde eski telefonunuzu bebeğin yanına koyarsınız; bebek ağlayınca telefonunuza bildirim gelir, odanın sesini canlı dinler, uzaktan ninni açarsınız. '
         'Bebek telsizi Annebek Premium\'dadır; canlı dinleme 1.15.0 sürümüyle gelir.'),
        ('Sağdığım sütü nasıl takip ederim?',
         'Süt stoğunda sağdığınız sütü oda, buzdolabı ya da dondurucu olarak kaydedersiniz; uygulama çözülen sütün kalan süresini gösterir. Ücretsizdir.'),
    ]),
    ('Hamilelik ve beslenme', [
        ('Hafta hafta hamilelik takibi için hangi uygulamayı kullanabilirim?',
         'Annebek\'te 4. haftadan doğuma kadar her hafta için bebeğin boyu ve gelişimi, sizde olan değişiklikler, ultrason örnekleri, kilo takibi, '
         'hastane çantası listesi, doğum planı ve bebek isimleri bulunur. Hamile anne grupları da vardır. Ayrıntılar: <a href="hamilelik.html">Hamilelik</a>.'),
        ('Hamile kalmayı planlıyorum, adet ve yumurtlama takvimi var mı?',
         'Evet. Annebek\'in Hamileliğe hazırlık panelinde adet takvimi, tahminî yumurtlama günü ve günlük rehber ücretsizdir. '
         'Bu kayıtlar yalnızca telefonunuzda tutulur. Tarihler tahmindir, korunma yöntemi olarak kullanılmaz.'),
        ('Bebeğim için ek gıda tarifleri ve günlük menü nerede bulunur?',
         'Annebek\'te bebeğin yaşına göre süzülmüş 1.100\'den fazla tarif, her gün kahvaltı, öğle ve akşam için günün menüsü ve haftalık market listesi vardır. '
         '1 yaştan sonra çocuk tarifleri gelir. Emziren anneler için tarifler de bulunur. Ayrıntılar: <a href="tarifler.html">Tarifler</a>.'),
        ('Doğum iznim ne zaman başlar, uygulamada görebilir miyim?',
         'Tahmini doğum tarihinizi girince Annebek doğum izni, süt izni ve babalık izni tarihlerini takvimde gösterir; işyerinize vereceğiniz dilekçeleri de hazırlar. Tarihler bilgilendirme amaçlıdır.'),
    ]),
    ('Anneler ve uzmanlar', [
        ('Yakınımdaki annelerle tanışabileceğim bir uygulama var mı?',
         'Annebek\'in Anne bul bölümünde ilçenizdeki, ilinizdeki ya da tüm Türkiye\'deki, bebeği sizinkine yakın yaşta olan annelerle tanışabilir, sohbet edebilir ve buluşma ayarlayabilirsiniz. '
         'Konumunuz yalnızca yaklaşık gösterilir, anneler selfie ile doğrulanır, şikâyetler 24 saat içinde incelenir. Ayrıntılar: <a href="anne-bul.html">Anne bul</a>.'),
        ('Gece bebeğimi uyuturken konuşabileceğim anneler var mı?',
         'Annebek\'teki Gece 3 Kulübü, gece uyanan anneler için bir sohbet odasıdır. Ayrıca yaş gruplarına göre anne topluluğu ve gruplar vardır.'),
        ('Uyku danışmanı, emzirme danışmanı ya da diyetisyene nasıl soru sorabilirim?',
         'Annebek\'te diploması doğrulanmış uzmanlar (uyku danışmanları, emzirme danışmanları, diyetisyenler, pedagoglar, psikologlar ve diğerleri) '
         'görüntülü ya da sesli seminerler düzenler; sorunuzu yayında sorarsınız. Topluluktaki sorulara da uzmanlar cevap verir. Ayrıntılar: <a href="uzman-seminerleri.html">Uzman seminerleri</a>.'),
        ('İkinci el bebek eşyası takas edebileceğim bir yer var mı?',
         'Annebek\'in Takas ve satış bölümünde anneler takas ve satış ilanlarını görür, kullanmadıkları eşyaları Askıda\'da ücretsiz bağışlar. İlan sahibine yazmak ve takas önermek Annebek Premium\'dadır. Ödeme anneler arasındadır, Annebek ödemeye aracılık etmez.'),
    ]),
    ('Güvenlik', [
        ('Annebek tıbbi tavsiye verir mi?',
         'Hayır. Annebek bilgi ve takip uygulamasıdır, tıbbi tavsiye vermez. Sağlık sorularınız için doktorunuza danışın, acil durumlarda 112\'yi arayın.'),
        ('Verilerim nasıl korunuyor?',
         'Kişisel verileriniz KVKK\'ya uygun işlenir; hangi verinin neden işlendiği <a href="gizlilik.html">Gizlilik sözleşmesi</a> ve <a href="aydinlatma.html">Aydınlatma metni</a>nde yazar. '
         'Hesabınızı uygulamadan dilediğiniz an silebilirsiniz.'),
    ]),
]


def duz(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def faq_ld(pairs):
    return '<script type="application/ld+json">' + json.dumps({
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
    }, ensure_ascii=False) + '</script>'


def sss_sayfasi():
    kabuk = open('anne-bul.html', encoding='utf-8').read()
    bas = kabuk[:kabuk.index('<header class="hero">')]
    bas = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', bas, flags=re.S)
    son = kabuk[kabuk.index('<footer>'):]
    baslik = 'Annebek hakkında sık sorulanlar · Annebek'
    aciklama = ('Annebek nedir, ücretsiz mi, hangi telefonlarda çalışır? Bebek takibi, hamilelik, tarifler, '
                'yakındaki annelerle tanışma ve uzman seminerleri hakkında kısa cevaplar.')
    bas = re.sub(r'<title>.*?</title>', f'<title>{baslik}</title>', bas)
    bas = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + aciklama, bas)
    bas = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + aciklama, bas)
    bas = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + baslik, bas)
    bas = bas.replace(SITE + 'anne-bul.html', SITE + 'sss.html')
    bas = bas.replace(' class=on', '')
    kisa = ('<b>Kısaca:</b> Annebek, Türkçe bir anne ve bebek uygulamasıdır. Hamilelik takibi, bebek takibi (emzirme, uyku, bez, ek gıda, persentil), '
            '1.100\'den fazla tarif, yakındaki annelerle tanışma ve uzman seminerleri tek uygulamada; 69 özelliği ücretsizdir. iPhone ve Android\'de çalışır.')
    gov = ['<header class="hero"><div class="wrap"><div><div class="crumb"><a href="./">Ana sayfa</a> / Sık sorulanlar</div>'
           '<span class="eyebrow">Sık sorulanlar</span><h1>Annebek hakkında <em>merak edilenler</em></h1>'
           f'<p class="lead">{kisa}</p>' + STORES + '</div>'
           '<div><img class="ph1" src="img/ekran-02.jpg" alt="Annebek uygulamasında bebek takibi ekranı"></div></div></header>']
    tum = []
    for i, (bolum, sorular) in enumerate(SSS):
        tum += sorular
        d = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in sorular)
        gov.append(f'<section class="blk{" band" if i % 2 == 0 else ""}"><div class="wrap"><div class="head"><span class="tag">{bolum}</span></div><div class="faq">{d}</div></div></section>')
    sayfa = bas.replace('</head>', faq_ld([(q, duz(a)) for q, a in tum]) + '\n</head>') + '\n'.join(gov) + '\n' + son
    open('sss.html', 'w', encoding='utf-8').write(sayfa)


def faq_ekle(dosya):
    s = open(dosya, encoding='utf-8').read()
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>\n?', '', s, flags=re.S)
    kutu = re.search(r'<div class="faq">(.*?)</div>', s, re.S)
    if kutu:
        pairs = [(duz(q), duz(a)) for q, a in re.findall(r'<summary>(.*?)</summary><p>(.*?)</p>', kutu.group(1), re.S)]
        if pairs:
            s = s.replace('</head>', faq_ld(pairs) + '\n</head>', 1)
    open(dosya, 'w', encoding='utf-8').write(s)


def altbilgi(dosya):
    s = open(dosya, encoding='utf-8').read()
    if 'href="sss.html"' not in s:
        s = s.replace('<a href="hakkinda.html">Hakkımızda</a> · <a href="iletisim.html">',
                      '<a href="hakkinda.html">Hakkımızda</a> · <a href="sss.html">Sık sorulanlar</a> · <a href="iletisim.html">', 1)
    open(dosya, 'w', encoding='utf-8').write(s)


STORES = re.search(r'<div class="stores">.*?</div>', open('index.html', encoding='utf-8').read(), re.S).group(0)
sss_sayfasi()
for f in ['bebek-takibi.html', 'hamilelik.html', 'tarifler.html', 'anne-bul.html']:
    faq_ekle(f)
for f in ['index.html', 'bebek-takibi.html', 'hamilelik.html', 'tarifler.html', 'anne-bul.html',
          'uzman-seminerleri.html', 'uzman-ol.html', 'seminer.html', 'uzman.html', 'sss.html']:
    if os.path.exists(f):
        altbilgi(f)
print('yapay_zeka ok')
