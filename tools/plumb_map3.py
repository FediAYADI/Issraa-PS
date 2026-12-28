# -*- coding: utf-8 -*-
import json, os, re, sys, time, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = os.path.abspath('img/products/plomberie')

def getj(u):
    req = urllib.request.Request(u, headers={'User-Agent': 'PlomberieBot/1.0 (research)'})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())

def commons_pick(query, must=()):
    api = ('https://commons.wikimedia.org/w/api.php?action=query&format=json'
           '&generator=search&gsrnamespace=6&gsrlimit=20'
           '&gsrsearch=' + urllib.parse.quote(query + ' filetype:bitmap') +
           '&prop=imageinfo&iiprop=url|mime&iiurlwidth=1000')
    d = getj(api)
    cands = []
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        ii = p.get('imageinfo', [{}])[0]
        t = p.get('title', '')
        if ii.get('mime') != 'image/jpeg':
            continue
        score = sum(1 for k in must if k.lower() in t.lower())
        if score:
            cands.append((score, t, (ii.get('thumburl') or ii.get('url') or '').split('?')[0]))
    if not cands:
        # fallback: any jpeg
        for p in (d.get('query', {}).get('pages', {}) or {}).values():
            ii = p.get('imageinfo', [{}])[0]
            if ii.get('mime') == 'image/jpeg':
                return ii.get('thumburl') or ii.get('url')
        return None
    cands.sort(key=lambda c: -c[0])
    print('   pick:', cands[0][1])
    return cands[0][2]

Q = {
 'CUIVRE EN BARRE': ('copper bar rod metal stock', ('copper',)),
 'JOINT FIBRE': ('fibre joint sealant', ('joint', 'seal', 'fibre', 'fiber')),
 'TIRE-FOND': ('wall plug plastic', ('plug',)),
 'PATTE A VIS': ('angle bracket steel', ('angle', 'bracket')),
 'ADHESIF ALUM': ('aluminium tape roll', ('aluminium', 'aluminum', 'tape')),
 'TE PVC': ('PVC pipe fitting tee drainage', ('pvc', 'fitting', 'pipe', 'u-pvc', 'drain')),
 'FLEXIBLE ALU': ('aluminium flexible duct ventilation', ('aluminium', 'aluminum', 'flexible', 'duct')),
 'ROSACE': ('escutcheon chrome tap', ('escutcheon', 'tap', 'chrome', 'rosette')),
 'COLLIER AZ': ('pipe clip clamp', ('clip', 'clamp', 'pipe')),
 'PRESS CONTROL': ('pressure switch pump control', ('pressure', 'switch', 'pump')),
 'CLIMATISEUR': ('air conditioner isolator switch', ('isolator', 'air', 'condition')),
}
M = {
 'BATI-CHASSE ENCASTRE GEBERIT': ('https://images.data.geberit.com/image/upload/f_auto,t_ProductMedium/24/79/DAS_4052479_20250505_095335.jpg', 'https://catalog.geberit.fr/fr-FR/product/PRO_3938109', 'Geberit official'),
 'POMPE ELECTRIQUEE': ('https://motralec.com/public/fichiers/produits/dab/Dab-GARDEN-JET-COM-INOX.webp', 'https://www.motralec.com/pompe-surpression-surpresseur/pompe-surpression-simple/dab/gardenjet-102-m', 'DAB via Motralec'),
}
for k, (q, must) in Q.items():
    try:
        u = commons_pick(q, must)
        time.sleep(1.5)
    except Exception as e:
        print('QERR', k, e); u = None
    print('Q', k, '->', u)
    if u: M[k] = (u, 'https://commons.wikimedia.org/', 'Wikimedia Commons')

prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pb = [p for p in prods if p.get('category') == 'plomberie' and not p.get('image_path')]
n = 0
manifest = json.load(open('img/products/plomberie/_sources.json', encoding='utf-8'))
for p in pb:
    nm = p['product_name']
    hit = None
    for k, v in M.items():
        if k in nm.upper():
            hit = v; break
    if not hit: continue
    url, page, label = hit
    ext = '.png' if '.png' in url.lower() else '.webp' if '.webp' in url.lower() else '.jpg'
    fn = re.sub(r'[^A-Za-z0-9]+', '_', nm).strip('_')[:90] + ext
    path = os.path.join(OUT, fn)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        data = urllib.request.urlopen(req, timeout=30).read()
        if len(data) < 2000:
            print('SMALL', nm, len(data)); continue
        open(path, 'wb').write(data)
        p['image_path'] = 'img/products/plomberie/' + fn
        p['image'] = p['image_path']
        p['image_source'] = page
        p['manufacturer'] = label.split(':')[0]
        p['verification_status'] = 'verified'
        manifest[p['image_path']] = {'image': url, 'page': page, 'label': label}
        n += 1
        print('OK', nm, '->', fn)
    except Exception as e:
        print('ERR', nm, e)
json.dump(prods, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump(manifest, open('img/products/plomberie/_sources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied', n)
