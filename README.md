# Annebek web sayfaları

Bu klasör herkese açık bir GitHub deposuna (ör. `miniktabak-web`) olduğu gibi yüklenir.
Depo > Settings > Pages > "Deploy from a branch" > `main` / `(root)`.

- `index.html`: tanıtım (özellikler, ücretsiz özellikler, yaklaşan etkinlikler, Anne bul, uzmanlar) + destek ve hesap silme (`#hesap-silme`). Elle düzenlenir. Etkinlik kartlarında "Katıl" düğmesi hesap/ sayfasına gider. Uygulama bu sayfaya DEĞİL, hakkinda.html'e bağlantı verir (Apple 3.1.1/3.1.3, Berkay kararı 02.12).
- `bebek-takibi.html`, `hamilelik.html`, `tarifler.html`, `anne-bul.html`, `uzman-seminerleri.html` (canlı etkinlik listesi), `uzman-ol.html`: `python3 kaynak/sayfalar.py` ile üretilir, elle düzenlemeyin; ortak stil `sayfa.css`. Sitede uzman geliri/oranı ve uzman koduna hediye YAZILMAZ (Berkay 09.12).
- `uzman.html`: uzman sayfası (`?u=<uzman id>`): fotoğraf, alan, tanıtım, yaklaşan etkinlikler, "Uygulamada aç" (ac.html) ve paylaş düğmesi. `&k=KOD` ile uzmanın davet kodu sayfada büyük görünür ve uygulamaya geçer. Ana sayfadaki uzman kartları da buraya gider. Veri `web_experts()` (minik-tabak `supabase/web-uzmanlar.sql`) ile gelir; yalnız ad, alan, unvan, tanıtım, şehir ve fotoğraf. SQL yoksa ana sayfada eski uzman tanıtımı görünür.
- `uzman-ortak.js`: uzman alan adları (uygulamadaki EXPERT_KINDS ile aynı tutulmalı) ve fotoğraf adresi.
- `robots.txt`, `sitemap.xml`, `404.html`, `favicon.ico`, `img/ikon-64.png`, `img/ikon-180.png`, `img/paylasim.jpg` (WhatsApp/Instagram önizleme görseli, 1200x630).
- `hakkinda.html`: uygulamanın "Web sitemiz" düğmesinin açtığı sayfa. Satış, fiyat, ödeme ve index.html / hesap/ bağlantısı KONMAZ; yasal sayfaların menüsü de buraya döner.
- `img/`: ana sayfa fotoğrafları (Pexels, kaynaklar minik-tabak/assets/photos/KAYNAKLAR.md) ve App Store ekran görüntülerinden kırpılmış ekranlar.
- `ayar.js`: ana sayfadaki etkinlik listesi için herkese açık Supabase adresi ve anahtarı. minik-tabak deposundaki "Web hesabı" iş akışı yazar; yoksa liste yerine uygulamaya yönlendiren bir not görünür.
- `hesap/`: uygulamanın web sürümü (annebek.app/hesap). minik-tabak deposundaki "Web hesabı" iş akışı otomatik günceller; elle düzenlemeyin.
- `gizlilik.html`: gizlilik politikası (Play Console'a bu adres girilir)
- `kosullar.html`: kullanım koşulları
- `iletisim.html`, `on-bilgilendirme.html`, `mesafeli-satis.html`, `iade-iptal.html`: ödeme kuruluşu başvurusu için yasal sayfalar (sağlayıcı adı ve logosu yazılmaz). Elle düzenlenir; `[KÖŞELİ PARANTEZ]` alanları şirket kurulunca doldurulur.
- `aile.html`: eşe davet bağlantısı (annebek.app/aile?a=KOD): aile kodunu gösterir, uygulamada katılma formunu kodu yazılmış açar (`miniktabak://aile/KOD`, minik-tabak `src/lib/bekleyenAileKodu.ts`). Elle düzenlenir.
- `ac.html`: paylaşım bağlantıları (`?u=<uzman>` / `?e=<etkinlik>`); uygulama yüklüyse açar, değilse mağaza düğmeleri. Elle düzenlenir.
- `ozet.html`: "Takip özetini paylaş" bağlantısı (`#<özet>`). Özet adresin # kısmında taşınır, sunucuya gitmez; 7 gün sonra açılmaz. Elle düzenlenir.

Metinler `src/legal.ts` içinden `npm run yasal-sayfalar` ile üretilir; elle düzenlemeyin.

## Seminer sayfası (09.12.2026)
`seminer.html?e=<etkinlik>` (seminer.js): ayrıntılar, uzman, kontenjan; ücretli seminerde bilet. Web satışı `app_flags.tami_seminer` açıkken (Tami Sanal POS ortak ödeme sayfası, dönüş `functions/tami-donus`) web'e özel %10 indirim (Premium %15), tek çekim (minik-tabak `supabase/web-bilet.sql`, `functions/odeme` `seminer_baslat`), kapalıyken "Annebek uygulamasında bilet al". Giriş e-posta koduyla (yeni hesap açılmaz). Web bileti aynı hesaba yazılır; uygulama "Katıl" gösterir, tekrar ödeme istemez. Sayfa `kaynak/sayfalar.py` ile üretilir.

## C5 Lüks tasarım (13.12.2026)
Tüm sayfalar `</head>` öncesinde `c5.css` (ve iki yazı tipi ön yüklemesi) yükler; yeni görünüm buradadır: başlık Fraunces, gövde Plus Jakarta Sans (`font/`, sitenin kendi içinden), tek gölge. Renkler 14.12.2026 Berkay kararıyla 1.12.2 renkleri (vurgu #D63C78, zemin #F7F5FA) ve 1.12.2 logosu. Sayfaların kendi stilleri yerinde durur, `c5.css` en son yüklenip üzerine yazar. Yeni sayfa eklenirse bu satırlar da eklenmeli; `kaynak/sayfalar.py` kendisi ekler. `404.html` mutlak yol (`/c5.css`) kullanır.

## Yapay zekâ önerileri (20.12.2026)
ChatGPT, Gemini, Perplexity gibi asistanlar Annebek'i doğru tanısın ve önersin diye:
- `sss.html`: annelerin asistanlara sorduğu sorulara kısa cevaplar. `kaynak/yapay_zeka.py` ile üretilir (`sayfalar.py` sonunda kendisi de çalışır); sorular o dosyada.
- Özellik sayfalarındaki "Sık sorulanlar" bölümlerinden FAQPage yapılandırılmış verisi aynı betikle eklenir (görünüm değişmez). Ana sayfadaki MobileApplication verisinde açıklama ve özellik listesi var; özellik eklenince güncelleyin.
- `llms.txt`: yapay zekâ asistanları için sitenin kısa özeti. Yeni bölüm ya da sayfa eklenince güncelleyin.
- `robots.txt`: yapay zekâ arama botlarına açık izin.
- IndexNow: `.github/workflows/indexnow.yml`, main'e her yayında sitemap'teki sayfaları Bing/Yandex'e bildirir. Anahtar dosyası kökteki 32 haneli `.txt`; silmeyin.
