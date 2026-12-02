# Annebek web sayfaları

Bu klasör herkese açık bir GitHub deposuna (ör. `miniktabak-web`) olduğu gibi yüklenir.
Depo > Settings > Pages > "Deploy from a branch" > `main` / `(root)`.

- `index.html`: tanıtım (özellikler, ücretsiz özellikler, yaklaşan etkinlikler, Anne bul, uzmanlar) + destek ve hesap silme (`#hesap-silme`). Elle düzenlenir. Satış/ödeme/fiyat konmaz: uygulama bu sayfaya bağlantı verir (Apple).
- `img/`: ana sayfa fotoğrafları (Pexels, kaynaklar minik-tabak/assets/photos/KAYNAKLAR.md) ve App Store ekran görüntülerinden kırpılmış ekranlar.
- `ayar.js`: ana sayfadaki etkinlik listesi için herkese açık Supabase adresi ve anahtarı. minik-tabak deposundaki "Web hesabı" iş akışı yazar; yoksa liste yerine uygulamaya yönlendiren bir not görünür.
- `hesap/`: uygulamanın web sürümü (annebek.app/hesap). minik-tabak deposundaki "Web hesabı" iş akışı otomatik günceller; elle düzenlemeyin.
- `gizlilik.html`: gizlilik politikası (Play Console'a bu adres girilir)
- `kosullar.html`: kullanım koşulları
- `iletisim.html`, `on-bilgilendirme.html`, `mesafeli-satis.html`, `iade-iptal.html`: ödeme kuruluşu (iyzico/PayTR) başvurusu için yasal sayfalar. Elle düzenlenir; `[KÖŞELİ PARANTEZ]` alanları şirket kurulunca doldurulur.
- `ac.html`: paylaşım bağlantıları (`?u=<uzman>` / `?e=<etkinlik>`); uygulama yüklüyse açar, değilse mağaza düğmeleri. Elle düzenlenir.
- `ozet.html`: "Takip özetini paylaş" bağlantısı (`#<özet>`). Özet adresin # kısmında taşınır, sunucuya gitmez; 7 gün sonra açılmaz. Elle düzenlenir.

Metinler `src/legal.ts` içinden `npm run yasal-sayfalar` ile üretilir; elle düzenlemeyin.
