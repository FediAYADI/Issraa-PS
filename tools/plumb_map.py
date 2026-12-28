# -*- coding: utf-8 -*-
import json, os, re, sys, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = os.path.abspath('img/products/plomberie')
os.makedirs(OUT, exist_ok=True)

pages = json.load(open('sopal_pages.json'))    # robinetterie
fits = json.load(open('sopal_fit_pages.json'))  # plomberie fittings

lookup = []
for u, v in pages.items():
    if v['prod_imgs']:
        lookup.append((v['title'].lower(), v['prod_imgs'][0], u, v['series']))
for u, v in fits.items():
    if v['img']:
        parts = u.split('/')
        sec = parts[5] + '/' + parts[6] if len(parts) > 6 else ''
        lookup.append((v['title'].lower(), v['img'], u, sec))

def find(*needles, series=None):
    for t, img, u, s in lookup:
        if series and not s.startswith(series):
            continue
        if all(n in t for n in needles):
            return img, u
    return None, None

SPECS = {
 'MITIGEUR DE BIDET JERBA': (['mitigeur de bidet'], '19-djerba'),
 'MITIGEUR DE BIDET SOUSSE': (['mitigeur de bidet'], '14-sousse'),
 'MITIGEUR DE BAIN-DOUCHE JERBA': (['mitigeur de bain-douche'], '19-djerba'),
 'MITIGEUR DE BAIN-DOUCHE SOUSSE': (['mitigeur de bain-douche'], '14-sousse'),
 'MELANGEUR DE BAIN-DOUCHE TOZEUR': (['mélangeur de bain-douche'], '17-tozeur'),
 'MITIGEUR DE DOUCHE JERBA': (['mitigeur de douche'], '19-djerba'),
 'MITIGEUR DE DOUCHE SOUSSE': (['mitigeur de douche'], '14-sousse'),
 'MITIGEUR EVIER BIZERTE': (['mitigeur d’évier long'], '12-bizerte'),
 'MITIGEUR D\'EVIER JERBA': (['col de cygne'], '19-djerba'),
 'MITIGEUR D\'EVIER SOUSSE': (['col de cygne'], '14-sousse'),
 'MITIGEUR DE LAVABO JERBA': (['mitigeur de lavabo'], '19-djerba'),
 'MITIGEUR DE LAVABO SOUSSE': (['mitigeur de lavabo'], '14-sousse'),
 'MELANGEUR DE LAVABO TOZEUR': (['mélangeur de lavabo'], '17-tozeur'),
 'MITIGEUR DE TOILETTE JERBA': (['mitigeur de toilette'], '19-djerba'),
 'MITIGEUR DE TOILETTE SOUSSE': (['mitigeur de toilette'], '14-sousse'),
 'ROBINET DE TOILETTE JERBA': (['robinet de toilette'], '19-djerba'),
 'ROBINET DE TOILETTE SOUSSE': (['robinet de toilette'], '14-sousse'),
 'ROBINET DE JARDIN 1/2" - SOPAL': (['robinet de jardin'], '63-vannes-et-robinets'),
 'BATI-CHASSE ENCASTRE B.CARRE': (['bati-chasse'], None),
 'BATI-CHASSE ENCASTRE B.ROND': (['bati-chasse'], None),
 'BOUCHON COLLECTEUR 3/4 F': (['bouchon femelle'], '60-collecteurs'),
 'BOUCHON COLLECTEUR 3/4 M': (['bouchon male'], '60-collecteurs'),
 'SUPPORT COLLECTEUR DOUBLE': (['support collecteurs double'], None),
 'SUPPORT COLLECTEUR SIMPLE': (['support collecteur simple'], None),
 'COLLECTEUR INCLINE': (['collecteurs inclines e 36'], None),
 'CREPINE 26/34': (['crepine'], '61-systeme-eau'),
 'BOUCHON PLASTIC': (['bouchon male avec joint'], None),
 'BOUCHON TUBE PEX': (['bouche tube pex 16 bleu'], None),
 'ATTACHE TUBE PEX': (['attache tube a visser'], None),
 'BI-APPLIQUE A SERTIR PEX': (['raccord coude t femelle biapplique'], '64-raccords/45'),
 'RACCORD COUDE A SERTIR': (['raccord coude t femelle'], '64-raccords/48'),
 'RACCORD DROIT 1" 26 A SERTIR': (['raccord droit t femelle'], '64-raccords/45'),
 'RACCORD DROIT A VISSER 1/2F PEX16': (['raccord droit t femelle'], '64-raccords/48'),
 'RACCORD DROIT A VISSER 1/2M PEX16': (['raccord droit t male'], '64-raccords/48'),
 'RACCORD DROIT A VISSER 16*16': (['raccord droit tt'], '64-raccords/48'),
 'RACCORD DROIT A VISSER 20*20': (['raccord droit tt'], '64-raccords/48'),
 'RACCORD DROIT MF A VISSER': (['reduction droite a visser'], None),
 'RACCORD COUDE PEX 20-20': (['raccord coude tt'], '64-raccords/48'),
 'TE PEX 16 A SERTIR': (['raccord en te tt male'], '64-raccords/45'),
 'TE PEX 20 A VISSER': (['raccord en te tt male'], '64-raccords/48'),
 'TE REGLAGE RADIATEUR': (['te de reglage male + olive'], None),
 'TE RADIATEUR REGLABLE PEX': (['te de reglage male pour tube multicouches'], None),
 'ROBINET RADIATEUR CUIVRE': (['robinet de radiateur male + olive'], None),
 'ROBINET RADIATEUR PEX': (['robinet de radiateur male pour tube multicouches'], None),
 'VANNE BS COUDEE': (['vanne a bs equerre ecrou + buse'], None),
 'VANNE EQUERRE ECROU LIBRE F PEX': (['vanne a bs equerre ecrou libre pour tubes multicouches'], None),
 'VANNE BS EQUERRE ECROU FOU': (['vanne a bs equerre ecrou libre pour tubes multicouches'], None),
 'VANNE COUDE 3/4 F': (['vanne a bs equerre ecrou + buse'], None),
 'VANNE EQUERRE 3/4 F': (['vanne a bs equerre ecrou libre'], None),
 'VANNE BS 1/2MM': (['vanne a bs mm avec levier'], None),
 'VANNE B.SPHERIQUE 3/4 FF': (['vanne bs ff'], None),
 'VANNE BS GAZ 3/4': (['vanne gaz a bs applique'], None),
 'VANNE BS GAZ 1/2': (['vanne gaz a bs ff avec levier'], None),
 'VANNE A VISSER 20*3/4': (['vanne a bs mf avec levier'], None),
 'ROBINET GAZ A SOUDER': (['robinet de gaz domestique avec buses'], None),
}

prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pb = [p for p in prods if p.get('category') == 'plomberie']

matched, nomatch = {}, []
for p in pb:
    n = p['product_name'].upper()
    hit = False
    for key, (needles, series) in SPECS.items():
        if key in n:
            img, u = find(*needles, series=series)
            if img:
                matched[p['product_name']] = (img, u); hit = True
            else:
                nomatch.append((p['product_name'], needles, series))
            break
    if not hit and not any(p['product_name'] == nm for nm, _, _ in nomatch):
        nomatch.append((p['product_name'], 'NO-SPEC', None))

def safe(s):
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')[:90]

mapping = {}
for name, (imgurl, page) in matched.items():
    ext = '.png' if '.png' in imgurl.lower() else '.jpg'
    fn = safe(name) + ext
    path = os.path.join(OUT, fn)
    try:
        data = urllib.request.urlopen(urllib.request.Request(imgurl, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read()
        if len(data) < 2000:
            print('SMALL', name, len(data)); continue
        open(path, 'wb').write(data)
        mapping[name] = {'file': 'img/products/plomberie/' + fn, 'img': imgurl, 'page': page}
    except Exception as e:
        print('DLERR', name, e)

json.dump(mapping, open('plumb_map.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('matched', len(matched), 'downloaded', len(mapping), 'of', len(pb))
print('--- unmatched ---')
for nm, nd, sr in nomatch: print(' ', nm, '|', nd, sr)
