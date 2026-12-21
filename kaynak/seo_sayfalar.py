# Google'da ve yapay zekâ aramalarında çıkmak için uygulamanın içeriğinden açık web sayfaları üretir (22.12.2026):
#  - tarif/<ad>.html          : uygulamadaki her bebek tarifi ayrı sayfa (Recipe yapılandırılmış verisi)
#  - bebek-tarifleri/<n>-aylik.html : aya göre tarif listeleri
#  - hamilelik-haftasi/<n>-hafta.html : hamileliğin her haftası (4-42)
#  - bebek-gelisimi/<n>-aylik-bebek.html : ilk yılın her ayı (1-12) + atak haftaları
#  - sitemap.xml, llms.txt ve tarifler/hamilelik/bebek-takibi sayfalarına bağlantılar
# Veri: kaynak/seo/veri.json (uygulama deposundaki src/data'dan; yenilemek için kaynak/seo/veri_al.ts, README'ye bkz.).
# Çalıştırma (depo kökünden): python3 kaynak/seo_sayfalar.py   — yalnız kendi ürettiği dosyalara ve işaretli bloklara dokunur.
# Metinlerde fiyat, ödeme kuruluşu adı, "doktor onaylı" gibi ifadeler YAZILMAZ; sağlık sayfalarında "tıbbi tavsiye değildir" notu bulunur.
import html, json, os, re, shutil, datetime

os.chdir(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://annebek.app/'
BUGUN = datetime.date.today().isoformat()
V = json.load(open('kaynak/seo/veri.json', encoding='utf-8'))
E = html.escape

TR = str.maketrans({'ç': 'c', 'ğ': 'g', 'ı': 'i', 'İ': 'i', 'ö': 'o', 'ş': 's', 'ü': 'u', 'Ç': 'c', 'Ğ': 'g', 'Ö': 'o', 'Ş': 's', 'Ü': 'u', 'â': 'a', 'î': 'i', 'û': 'u'})


def slug(s):
    s = s.translate(TR).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:80]


ALFABE = 'abcçdefgğhıijklmnoöprsştuüvyz'


def tr_sira(s):
    return [ALFABE.index(c) if c in ALFABE else 100 + ord(c) for c in kucuk(s)]


def kucuk(s):
    return s.replace('I', 'ı').replace('İ', 'i').lower()


# ---------------- ortak kabuk ----------------
_k = open('tarifler.html', encoding='utf-8').read()
BAS = _k[:_k.index('<header class="hero">')]
BAS = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', BAS, flags=re.S)
BAS = BAS.replace(' class=on', '')
SON = _k[_k.index('<footer>'):]


def stores(ct):
    return ('<div class="stores">'
            f'<a class="store" href="https://apps.apple.com/app/apple-store/id6837655660?pt=129844392&amp;ct={ct}&amp;mt=8">'
            '<svg viewBox="0 0 24 24"><path d="M16.4 12.7c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1zM13.9 5.1c.7-.9 1.2-2 1.1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.1.1 2.3-.6 3-1.5z"/></svg>'
            '<span><small>App Store\'dan</small><b>İndirin</b></span></a>'
            f'<a class="store" href="https://play.google.com/store/apps/details?id=com.miniktabak.app&amp;referrer=utm_source%3D{ct}">'
            '<svg viewBox="0 0 24 24"><path d="M3.6 2.2 13.4 12l-9.8 9.8c-.4-.2-.6-.6-.6-1.1V3.3c0-.5.2-.9.6-1.1zm11 11 2.6 2.6-11.4 6.5 8.8-9.1zm3.9-3.7 2.9 1.7c.8.5.8 1.6 0 2.1l-2.9 1.7-2.8-2.8 2.8-2.7zM5.8 1.7l11.4 6.5-2.6 2.6-8.8-9.1z"/></svg>'
            '<span><small>Google Play\'den</small><b>İndirin</b></span></a></div>')


def sayfa(yol, baslik, aciklama, govde, ld=()):
    b = BAS
    b = re.sub(r'<title>.*?</title>', lambda m: f'<title>{E(baslik)}</title>', b)
    for ad in ('name="description"', 'property="og:description"'):
        b = re.sub(r'(<meta ' + ad + r' content=")[^"]*', lambda m: m.group(1) + E(aciklama), b)
    b = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(baslik), b)
    b = b.replace(SITE + 'tarifler.html', SITE + yol)
    # alt klasördeki sayfalar kök dosyaları (css, img, font) aynı yoldan bulsun
    b = b.replace('<meta charset="utf-8">', '<meta charset="utf-8"><base href="/">', 1)
    b = b.replace('<link rel="stylesheet" href="c5.css">', '<link rel="stylesheet" href="c5.css"><link rel="stylesheet" href="arama.css">', 1)
    for x in ld:
        b = b.replace('</head>', '<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n</head>', 1)
    os.makedirs(os.path.dirname(yol) or '.', exist_ok=True)
    open(yol, 'w', encoding='utf-8').write(b + govde + '\n' + SON)
    URLS.append(yol)


def kirinti(*parca):
    # parca: (ad, yol) ... son öğe yalnız ad
    lst = [{'@type': 'ListItem', 'position': 1, 'name': 'Ana sayfa', 'item': SITE}]
    h = ['<a href="./">Ana sayfa</a>']
    for i, p in enumerate(parca):
        if isinstance(p, tuple):
            h.append(f'<a href="{p[1]}">{E(p[0])}</a>')
            lst.append({'@type': 'ListItem', 'position': i + 2, 'name': p[0], 'item': SITE + p[1]})
        else:
            h.append(E(p))
            lst.append({'@type': 'ListItem', 'position': i + 2, 'name': p})
    return '<div class="crumb">' + ' / '.join(h) + '</div>', {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': lst}


def uygulama_kutusu(baslik, metin, ct, resim='img/ekran-05.jpg'):
    return (f'<section class="blk band"><div class="wrap"><div class="appbox"><div><span class="tag">Ücretsiz uygulama</span><h2>{baslik}</h2>'
            f'<p>{metin}</p>{stores(ct)}</div><img loading="lazy" src="{resim}" alt="Annebek uygulaması"></div></div></section>')


URLS = []

# ---------------- tarifler ----------------
OGUN = {'kahvalti': 'Kahvaltı', 'ogle': 'Öğle yemeği', 'aksam': 'Akşam yemeği', 'ara': 'Ara öğün'}
ALERJEN = {'yumurta': 'yumurta', 'yerfistigi': 'yer fıstığı', 'sut': 'süt', 'gluten': 'gluten', 'balik': 'balık', 'susam': 'susam', 'kuruyemis': 'kuruyemiş'}
AYLAR = [6, 7, 8, 9, 10, 12]


def miktar(q):
    tam = int(q)
    k = round(q - tam, 2)
    kes = {0.25: '¼', 0.5: '½', 0.75: '¾', 0.33: '⅓', 0.67: '⅔'}.get(k)
    if kes:
        return (f'{tam} ' if tam else '') + kes
    return f'{q:g}'.replace('.', ',')


R = V['recipes']
SLUG = {}
kullan = set()
for r in R:
    s = slug(r['title'])
    if s in kullan:
        s = f"{s}-{r['minMonths']}-ay"
    n = 2
    while s in kullan:
        s = f"{slug(r['title'])}-{n}"; n += 1
    kullan.add(s)
    SLUG[r['id']] = f'tarif/{s}.html'


def uygun(r, ay):
    return r['minMonths'] <= ay and (not r.get('maxMonths') or r['maxMonths'] >= ay)


def ay_hub(ay):
    return f'bebek-tarifleri/{ay}-aylik.html' if ay < 12 else 'bebek-tarifleri/12-ay-ve-uzeri.html'


def ay_adi(ay):
    return f'{ay} aylık' if ay < 12 else '1 yaş ve üzeri'


def hub_icin(r):
    m = max(a for a in AYLAR if a <= max(6, r['minMonths']))
    return m


for r in R:
    yol = SLUG[r['id']]
    ay = r['minMonths']
    ogun = OGUN.get(r['type'], 'Tarif')
    aile = r.get('family')
    yasyazi = f'{ay}. aydan itibaren' if ay < 12 else '12. aydan itibaren'
    baslik = f"{r['title']} ({ay} ay+ bebek tarifi) · Annebek"
    malz = ', '.join(kucuk(x['name']) for x in r['ingredients'][:4])
    aciklama = (f"{yasyazi} bebekler için {kucuk(r['title'])} tarifi. Malzemeler: {malz}. "
                f"{r['prepMin']} dakikada hazır, tuz, şeker ve bal yok. Adım adım yapılışı.")[:300]
    kr, kld = kirinti(('Tarifler', 'tarifler.html'), (f'{ay_adi(hub_icin(r))} bebek tarifleri', ay_hub(hub_icin(r))), r['title'])
    cip = [yasyazi, f"{r['prepMin']} dakika", ogun, f"yaklaşık {r['kcal']} kcal / porsiyon"]
    if aile:
        cip.append(aile['serves'])
    alerj = [ALERJEN.get(a, a) for a in r['allergens']]
    li = ''.join(f"<li><b>{E(miktar(x['qty']))} {E(x['unit'])}</b> {E(x['name'])}</li>" for x in r['ingredients'])
    adim = ''.join(f'<li>{E(s)}</li>' for s in r['steps'])
    ek = ''
    if aile:
        ek += (f'<div class="not"><b>Bebeğin payı:</b> {E(aile.get("babyPortion", ""))}. '
               f'{E(str(aile.get("splitAfterStep", "")))}. adımdan sonra bebeğin payını ayırın.'
               + (f' <b>Yetişkinler için:</b> {E(aile["adultFinish"])}' if aile.get('adultFinish') else '') + '</div>')
    if r.get('tip'):
        ek += f'<div class="not"><b>İpucu:</b> {E(r["tip"])}</div>'
    if r.get('safety'):
        ek += f'<div class="not uyari"><b>Güvenlik:</b> {E(r["safety"])}</div>'
    if alerj:
        ek += f'<div class="not"><b>Alerjen içerir:</b> {", ".join(alerj)}. Bu besinleri bebeğinize ilk kez tek tek ve gündüz verin.</div>'
    benzer = [x for x in R if x['id'] != r['id'] and x['type'] == r['type'] and abs(x['minMonths'] - ay) <= 1]
    benzer = sorted(benzer, key=lambda x: (abs(x['minMonths'] - ay), x['id']))
    # her tarif farklı komşular görsün (iç bağlantılar dağılır)
    if benzer:
        k = sum(map(ord, r['id'])) % len(benzer)
        benzer = (benzer[k:] + benzer[:k])[:8]
    bl = ''.join(f'<a href="{SLUG[x["id"]]}">{E(x["title"])}<small>{x["minMonths"]}. aydan itibaren · {x["prepMin"]} dk</small></a>' for x in benzer)
    govde = (f'<header class="hero tarifhero"><div class="wrap"><div>{kr}<span class="eyebrow">{E(ogun)} · {E(yasyazi)}</span>'
             f'<h1>{E(r["title"])}</h1><p class="lead">{E(yasyazi)} bebekler için {E(kucuk(r["title"]))} tarifi. Tuz, şeker ve bal kullanılmaz; malzemeler bir bebek porsiyonu içindir'
             + (' (aile sofrası tarifinde tüm aile için)' if aile else '') + '.</p>'
             f'<div class="cips">{"".join(f"<span>{E(c)}</span>" for c in cip)}</div></div></div></header>'
             f'<section class="blk"><div class="wrap tarif"><div class="kutu"><h2>Malzemeler</h2><ul class="malz">{li}</ul></div>'
             f'<div class="kutu"><h2>Yapılışı</h2><ol class="adimlar">{adim}</ol>{ek}'
             '<p class="fine">Bebeğinize yeni bir besine başlamadan önce, özellikle alerji öyküsü varsa doktorunuza danışın. Bu sayfa tıbbi tavsiye değildir.</p></div></div></section>'
             + uygulama_kutusu('Bebeğinizin yaşına göre her gün yeni menü',
                               'Annebek\'te 1.000\'den fazla tarif bebeğinizin ayına göre süzülür; her gün kahvaltı, öğle ve akşam önerisi, haftalık market listesi ve favoriler ücretsizdir.',
                               'seo-tarif')
             + (f'<section class="blk"><div class="wrap"><div class="head"><h2>Benzer tarifler</h2></div><div class="more">{bl}</div>'
                f'<p class="alt-link"><a href="{ay_hub(hub_icin(r))}">Tüm {ay_adi(hub_icin(r))} bebek tarifleri →</a></p></div></section>' if bl else ''))
    ld = {'@context': 'https://schema.org', '@type': 'Recipe', 'name': r['title'], 'description': aciklama,
          'author': {'@type': 'Organization', 'name': 'Annebek', 'url': SITE},
          'prepTime': f"PT{r['prepMin']}M", 'totalTime': f"PT{r['prepMin']}M",
          'recipeCategory': ogun, 'recipeCuisine': 'Türk', 'inLanguage': 'tr',
          'keywords': f"{ay} aylık bebek tarifi, ek gıda, {kucuk(r['title'])}, bebek {ogun.lower()}",
          'recipeYield': aile['serves'] if aile else '1 bebek porsiyonu',
          'nutrition': {'@type': 'NutritionInformation', 'calories': f"{r['kcal']} kcal"},
          'recipeIngredient': [f"{miktar(x['qty'])} {x['unit']} {x['name']}" for x in r['ingredients']],
          'recipeInstructions': [{'@type': 'HowToStep', 'text': s} for s in r['steps']]}
    sayfa(yol, baslik, aciklama, govde, (ld, kld))

# aya göre tarif listeleri
for ay in AYLAR:
    yol = ay_hub(ay)
    liste = [r for r in R if uygun(r, ay)]
    yeni = [r for r in liste if r['minMonths'] == ay or (ay == 12 and r['minMonths'] >= 12) or (ay == 9 and r['minMonths'] == 9)]
    bol = []
    for t in ('kahvalti', 'ogle', 'aksam', 'ara'):
        xs = sorted([r for r in liste if r['type'] == t], key=lambda x: tr_sira(x['title']))
        if not xs:
            continue
        bol.append(f'<section class="blk{" band" if len(bol) % 2 == 0 else ""}"><div class="wrap"><div class="head"><span class="tag">{len(xs)} tarif</span><h2>{OGUN[t]}</h2></div>'
                   f'<ul class="tlist">{"".join(f"<li><a href=\"{SLUG[x['id']]}\">{E(x['title'])}</a> <small>{x['minMonths']}. ay+ · {x['prepMin']} dk</small></li>" for x in xs)}</ul></div></section>')
    adi = ay_adi(ay)
    baslik = f'{adi.capitalize()} bebek tarifleri ({len(liste)} tarif) · Annebek'
    aciklama = (f'{adi.capitalize()} bebekler için {len(liste)} ek gıda tarifi: kahvaltı, öğle, akşam ve ara öğün. '
                'Tuz, şeker ve bal yok; yaşa uygun kıvam, malzemeler ve adım adım yapılış.')
    kr, kld = kirinti(('Tarifler', 'tarifler.html'), f'{adi.capitalize()} bebek tarifleri')
    diger = ''.join(f'<a href="{ay_hub(a)}">{ay_adi(a).capitalize()}<small>bebek tarifleri</small></a>' for a in AYLAR if a != ay)
    giris = {6: 'Ek gıdaya yeni başlayan bebekler için yumuşak, pürüzsüz kıvamda ve tek tek tanıtılan besinlerle hazırlanmış tarifler.',
             7: 'Kıvamı biraz koyulaşan, yeni tatlarla tanışan bebekler için tarifler.',
             8: 'Çatalla ezilmiş, küçük parçalı kıvamlara geçen ve parmak yiyeceklere başlayan bebekler için tarifler.',
             9: 'Kendi yemeye hevesli bebekler için parmak yiyecekler, köfteler ve aileyle paylaşılan tarifler.',
             10: 'Aile sofrasına yaklaşan bebekler için doku ve tat çeşitliliği yüksek tarifler.',
             12: 'Bir yaşını geçen ve aile sofrasına katılan çocuklar için tarifler; püre ve lapalar bu yaşta menüden çıkar.'}[ay]
    govde = (f'<header class="hero tarifhero"><div class="wrap"><div>{kr}<span class="eyebrow">Ek gıda</span>'
             f'<h1>{E(adi.capitalize())} <em>bebek tarifleri</em></h1><p class="lead">{giris} Toplam {len(liste)} tarif'
             + (f', {len(yeni)} tanesi bu aya yeni giriyor' if yeni and ay != 6 else '') + '.</p></div></div></header>'
             + ''.join(bol)
             + uygulama_kutusu('Her gün ne pişireceğinizi düşünmeyin', 'Annebek bebeğinizin ayına göre her gün kahvaltı, öğle ve akşam menüsü önerir; beğenmediğinizi tek dokunuşla değiştirirsiniz. Ücretsizdir.', 'seo-tarif-ay')
             + f'<section class="blk"><div class="wrap"><div class="head"><h2>Diğer aylar</h2></div><div class="more">{diger}</div></div></section>')
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': f'{adi} bebek tarifleri', 'numberOfItems': len(liste),
          'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + SLUG[x['id']]} for i, x in enumerate(liste[:200])]}
    sayfa(yol, baslik, aciklama, govde, (ld, kld))

# ---------------- hamilelik haftaları ----------------
PW = {x['w']: x for x in V['PW']}
PD = V['D']['PREG_WEEK_DETAIL']
HAFTALAR = sorted(int(k) for k in PD)


def h_yol(w):
    return f'hamilelik-haftasi/{w}-hafta.html'


def trimester(w):
    return '1. trimester (ilk üç ay)' if w <= 13 else '2. trimester (ikinci üç ay)' if w <= 27 else '3. trimester (son üç ay)'


def paragraflar(s):
    return ''.join(f'<p>{E(p)}</p>' for p in s.split('\n\n') if p.strip())


for w in HAFTALAR:
    d = PD[str(w)]
    p = PW.get(w) or PW.get(min(PW, key=lambda k: abs(k - w)))
    ay = (w + 3) // 4 + (1 if w > 4 else 0)
    ay = min(9, max(1, round(w / 4.33 + 0.5)))
    boy = []
    if p and p['w'] == w:
        boy = [f"Bebeğin büyüklüğü: {p['size']}", f"Boyu: yaklaşık {p['len']}"] + ([f"Ağırlığı: yaklaşık {p['weight']}"] if p.get('weight') else [])
    baslik = f'Hamileliğin {w}. haftası: bebeğin gelişimi ve annede değişiklikler · Annebek'
    ilk = d['baby'].split('\n\n')[0]
    aciklama = f'{w} haftalık hamilelik: {ilk}'[:290]
    kr, kld = kirinti(('Hamilelik', 'hamilelik.html'), f'{w}. hafta')
    nav = ''
    if w - 1 in PD or str(w - 1) in PD:
        nav += f'<a href="{h_yol(w - 1)}">← {w - 1}. hafta</a>'
    if str(w + 1) in PD:
        nav += f'<a href="{h_yol(w + 1)}">{w + 1}. hafta →</a>'
    tum = ''.join(f'<a class="{"on" if x == w else ""}" href="{h_yol(x)}">{x}</a>' for x in HAFTALAR)
    faq = [(f'Hamileliğin {w}. haftasında bebek ne kadar büyüklükte?',
            (f"{w}. haftada bebek yaklaşık {p['size']} büyüklüğündedir; boyu {p['len']}" + (f", ağırlığı {p['weight']}" if p.get('weight') else '') + ' civarındadır. Ölçüler ortalamadır, her bebek farklı büyür.') if boy else ilk),
           (f'{w} haftalık hamile kaç aylıktır?', f'{w}. hafta yaklaşık olarak hamileliğin {ay}. ayına denk gelir ve {trimester(w)} dönemindedir.'),
           (f'{w}. haftada annede neler olur?', d['mom'].split('\n\n')[0])]
    govde = (f'<header class="hero tarifhero"><div class="wrap"><div>{kr}<span class="eyebrow">{E(trimester(w))}</span>'
             f'<h1>Hamileliğin <em>{w}. haftası</em></h1><p class="lead">{E(ilk)}</p>'
             + (f'<div class="cips">{"".join(f"<span>{E(c)}</span>" for c in boy)}</div>' if boy else '') + '</div></div></header>'
             f'<section class="blk"><div class="wrap tarif"><div class="kutu"><h2>Bebeğinizde bu hafta</h2>{paragraflar(d["baby"])}</div>'
             f'<div class="kutu"><h2>Sizde bu hafta</h2>{paragraflar(d["mom"])}'
             + (f'<div class="not"><b>Bu haftanın önerisi:</b> {E(d["tip"])}</div>' if d.get('tip') else '')
             + '<p class="fine">Bu sayfa genel bilgilendirme içindir, tıbbi tavsiye değildir. Kendinize ve bebeğinize özel sorular için doktorunuza danışın; acil durumlarda 112\'yi arayın.</p></div></div>'
             f'<div class="wrap"><div class="hnav">{nav}</div></div></section>'
             f'<section class="blk band"><div class="wrap"><div class="head"><span class="tag">Sık sorulanlar</span><h2>{w}. hafta hakkında</h2></div><div class="faq">'
             + ''.join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(faq)) + '</div></div></section>'
             + uygulama_kutusu('Hamileliğinizi hafta hafta takip edin',
                               'Annebek doğum tarihinize göre her hafta bebeğinizin gelişimini, sizdeki değişiklikleri, ultrason örneklerini, kilo takibini ve hastane çantası listesini gösterir. Aynı haftadaki hamile annelerle gruplarda konuşursunuz. Ücretsizdir.',
                               'seo-hamilelik', 'img/ekran-03.jpg')
             + f'<section class="blk"><div class="wrap"><div class="head"><h2>Tüm haftalar</h2></div><div class="haftalar">{tum}</div></div></section>')
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}
    sayfa(h_yol(w), baslik, aciklama, govde, (ld, kld))

# ---------------- bebek gelişimi (ay ay) ----------------
WK = V['W']['WEEKS']
LEAPS = V['W']['LEAPS']


def g_yol(m):
    return f'bebek-gelisimi/{m}-aylik-bebek.html'


for m in range(1, 13):
    haft = [x for x in WK if (m - 1) * 4.345 < x['w'] <= m * 4.345 + 0.01]
    atak = [x for x in LEAPS if (m - 1) * 4.345 < x['week'] <= m * 4.345 + 0.01]
    if not haft:
        continue
    baslik = f'{m} aylık bebek gelişimi: neler yapar, neler beklenir · Annebek'
    aciklama = f'{m} aylık bebek gelişimi hafta hafta: ' + ' '.join(x['happens'] for x in haft[:2])
    aciklama = aciklama[:290]
    kr, kld = kirinti(('Bebek takibi', 'bebek-takibi.html'), f'{m} aylık bebek')
    kart = ''.join(f'<div class="kutu"><span class="tag">{x["w"]}. hafta</span><h3>{E(x["title"])}</h3><p>{E(x["happens"])}</p>'
                   f'<p><b>Neler beklenir:</b> {E(x["expect"])}</p><p><b>Bunu deneyin:</b> {E(x["tryThis"])}</p></div>' for x in haft)
    ak = ''.join(f'<div class="not"><b>{x["n"]}. atak ({x["week"]}. hafta civarı): {E(x["title"])}.</b> {E(x["newSkills"])} '
                 f'<b>Belirtiler:</b> {E(x["signs"])} <b>Nasıl yardım edersiniz:</b> {E(x["help"])}</div>' for x in atak)
    nav = (f'<a href="{g_yol(m - 1)}">← {m - 1} aylık</a>' if m > 1 else '') + (f'<a href="{g_yol(m + 1)}">{m + 1} aylık →</a>' if m < 12 else '')
    tum = ''.join(f'<a class="{"on" if x == m else ""}" href="{g_yol(x)}">{x}</a>' for x in range(1, 13))
    faq = [(f'{m} aylık bebek neler yapar?', ' '.join(x['happens'] for x in haft)),
           (f'{m} aylık bebekte neler beklenir?', ' '.join(x['expect'] for x in haft))]
    if atak:
        faq.append((f'{m}. ayda atak haftası var mı?', ' '.join(f'{x["week"]}. hafta civarında {x["n"]}. atak görülebilir: {x["newSkills"]}' for x in atak)))
    govde = (f'<header class="hero tarifhero"><div class="wrap"><div>{kr}<span class="eyebrow">İlk yıl</span>'
             f'<h1>{m} aylık <em>bebek gelişimi</em></h1><p class="lead">{E(haft[0]["happens"])} Bebeğinizin bu aydaki gelişimi hafta hafta, atak haftaları ve evde deneyebileceğiniz küçük oyunlar.</p></div></div></header>'
             f'<section class="blk"><div class="wrap gelisim">{kart}</div>'
             + (f'<div class="wrap">{ak}</div>' if ak else '')
             + '<div class="wrap"><p class="fine">Her bebek kendi hızında gelişir; burada yazanlar ortalamadır, tıbbi tavsiye değildir. Gelişimle ilgili endişeniz varsa doktorunuza danışın.</p>'
             f'<div class="hnav">{nav}</div></div></section>'
             f'<section class="blk band"><div class="wrap"><div class="head"><span class="tag">Sık sorulanlar</span><h2>{m} aylık bebek</h2></div><div class="faq">'
             + ''.join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(faq)) + '</div></div></section>'
             + uygulama_kutusu('Bebeğinizin gelişimini günü gününe takip edin',
                               'Annebek\'te emzirme, uyku, bez ve büyüme kaydı tek dokunuşla tutulur; boy ve kilo WHO eğrilerinde gösterilir, atak haftalarından önce haber verilir. Eşinizle aynı defteri paylaşırsınız. Ücretsizdir.',
                               'seo-gelisim', 'img/ekran-02.jpg')
             + f'<section class="blk"><div class="wrap"><div class="head"><h2>Tüm aylar</h2></div><div class="haftalar">{tum}</div></div></section>')
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}
    sayfa(g_yol(m), baslik, aciklama, govde, (ld, kld))


# ---------------- mevcut sayfalara bağlantı blokları ----------------
def blok(dosya, ad, icerik, once='<section class="blk band"><div class="wrap"><div class="head"><span class="tag">Sık sorulanlar</span>'):
    s = open(dosya, encoding='utf-8').read()
    bas, son = f'<!--seo:{ad}-->', f'<!--/seo:{ad}-->'
    s = re.sub(re.escape(bas) + '.*?' + re.escape(son), '', s, flags=re.S)
    yer = s.find(once)
    if yer < 0:
        yer = s.index('<footer>')
    s = s[:yer] + bas + icerik + son + s[yer:]
    open(dosya, 'w', encoding='utf-8').write(s)


blok('tarifler.html', 'aylar', '<section class="blk"><div class="wrap"><div class="head"><span class="tag">Aya göre</span><h2>Bebeğinizin ayına göre tarifler</h2></div><div class="more">'
     + ''.join(f'<a href="{ay_hub(a)}">{ay_adi(a).capitalize()}<small>{sum(1 for r in R if uygun(r, a))} tarif</small></a>' for a in AYLAR) + '</div></div></section>')
blok('hamilelik.html', 'haftalar', '<section class="blk"><div class="wrap"><div class="head"><span class="tag">Hafta hafta</span><h2>Hamileliğin her haftası</h2></div><div class="haftalar">'
     + ''.join(f'<a href="{h_yol(x)}">{x}</a>' for x in HAFTALAR) + '</div></div></section>')
blok('bebek-takibi.html', 'aylar', '<section class="blk"><div class="wrap"><div class="head"><span class="tag">Ay ay</span><h2>Bebeğinizin gelişimi ay ay</h2></div><div class="haftalar">'
     + ''.join(f'<a href="{g_yol(x)}">{x}</a>' for x in range(1, 13)) + '</div></div></section>')
for f in ('tarifler.html', 'hamilelik.html', 'bebek-takibi.html'):
    s = open(f, encoding='utf-8').read()
    if 'href="arama.css"' not in s:
        s = s.replace('<link rel="stylesheet" href="c5.css">', '<link rel="stylesheet" href="c5.css"><link rel="stylesheet" href="arama.css">', 1)
    open(f, 'w', encoding='utf-8').write(s)

# ---------------- site haritası ----------------
sm = open('sitemap.xml', encoding='utf-8').read()
sm = re.sub(r'\s*<!--seo-->.*?<!--/seo-->', '', sm, flags=re.S)
oncelik = lambda u: '0.8' if u.startswith(('bebek-tarifleri/', 'hamilelik-haftasi/', 'bebek-gelisimi/')) else '0.6'
ek = '\n  <!--seo-->\n' + '\n'.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{BUGUN}</lastmod><priority>{oncelik(u)}</priority></url>' for u in URLS) + '\n  <!--/seo-->'
sm = sm.replace('\n</urlset>', ek + '\n</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)

# ---------------- llms.txt ----------------
ll = open('llms.txt', encoding='utf-8').read()
ll = re.sub(r'\n## Rehber sayfaları.*?(?=\n## |\Z)', '', ll, flags=re.S)
ll = ll.rstrip() + ('\n\n## Rehber sayfaları\n'
                    + ''.join(f'- [{ay_adi(a).capitalize()} bebek tarifleri]({SITE}{ay_hub(a)})\n' for a in AYLAR)
                    + ''.join(f'- [Hamileliğin {w}. haftası]({SITE}{h_yol(w)})\n' for w in HAFTALAR)
                    + ''.join(f'- [{m} aylık bebek gelişimi]({SITE}{g_yol(m)})\n' for m in range(1, 13)))
open('llms.txt', 'w', encoding='utf-8').write(ll)
print('seo:', len(URLS), 'sayfa')
