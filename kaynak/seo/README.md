# Arama rehberi sayfaları

`python3 kaynak/seo_sayfalar.py` (depo kökünden) şunları üretir: `tarif/` (her tarif), `bebek-tarifleri/` (aya göre), `hamilelik-haftasi/` (4-42. hafta), `bebek-gelisimi/` (1-12. ay); site haritası, llms.txt ve tarifler/hamilelik/bebek-takibi sayfalarındaki `<!--seo:...-->` blokları. Tekrar çalıştırmak güvenlidir.

Uygulamada tarif ya da hafta metni değişince veriyi yenileyin (uygulama deposu `/home/user/minik-tabak` yanındayken):

```
npx esbuild kaynak/seo/veri_al.ts --bundle --platform=node --outfile=/tmp/veri_al.js && node /tmp/veri_al.js && cp /tmp/seo/data.json kaynak/seo/veri.json
```
