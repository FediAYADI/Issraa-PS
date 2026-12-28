# -*- coding: utf-8 -*-
import json, re, os, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.abspath(__file__))
IMGDIR = os.path.join(ROOT, 'img', 'products', 'rideau store')
os.makedirs(IMGDIR, exist_ok=True)

UP = 'https://upload.wikimedia.org/wikipedia/commons/'
IMGS = {
 'roller_blackout.jpg': UP + 'a/a6/Total_Blackout_Cassette_Roller_Blind_With_Curtains.jpg',
 'roller_screen.jpg':   UP + '9/99/Roller_blind_%28window_blind%29.jpg',
 'zebra.jpg':           UP + '3/32/Zebra_blinds.jpg',
 'roller_double.jpg':   UP + '3/32/Zebra_blinds.jpg',
 'vertical.jpg':        UP + 'b/b5/Shadows_on_vertical_blinds.jpg',
 'papillon.jpg':        UP + '1/15/Plissegardiner.jpg',
 'silhouette.jpg':      UP + 'c/c9/Wabenplisee.jpg',
 'venetien.jpg':        UP + '4/4b/Slatted_venetian_blind%2C_Calle_del_Maestro_Amblar%2C_26%2C_46167_Xulilla%2C_Valencia%2C_Spain.jpg',
 'zebra_plisse.jpg':    UP + 'b/b5/Plissee_Faltstore.jpg',
 'valance.jpg':         UP + 'c/ca/Window_valance.jpg',
}
SRC = {k: 'Wikimedia Commons - ' + v.split('/')[-1].replace('%28','(').replace('%29',')').replace('%2C',',')
       for k, v in IMGS.items()}

def family(n):
    u = n.upper()
    if 'VALENCE' in u: return 'valance.jpg'
    if 'BANDE VERTICALE' in u: return 'vertical.jpg'
    if 'PAPILLON' in u: return 'papillon.jpg'
    if 'ROLLER' in u and 'DOUBLE' in u: return 'roller_double.jpg'
    if 'ROLLER' in u and 'BLACK OUT' in u: return 'roller_blackout.jpg'
    if 'ROLLER' in u: return 'roller_screen.jpg'
    if 'SILHOUETTE' in u: return 'silhouette.jpg'
    if 'VENITIEN' in u: return 'venetien.jpg'
    if 'ZEBRA' in u and 'PLISSE' in u: return 'zebra_plisse.jpg'
    if 'ZEBRA' in u: return 'zebra.jpg'
    return None

data = json.load(open(os.path.join(ROOT, 'product_catalogue.json'), encoding='utf-8'))
prods = [p for p in data if p['category'] == 'rideau store']
MAP = {}
for p in prods:
    f = family(p['product_name'])
    if f:
        MAP[p['product_name']] = 'img/products/rideau store/' + f
    else:
        print('UNMAPPED:', p['product_name'])
print('mapped', len(MAP), '/', len(prods))

# download
for fn, url in IMGS.items():
    path = os.path.join(IMGDIR, fn)
    if os.path.exists(path) and os.path.getsize(path) > 500:
        continue
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        blob = urllib.request.urlopen(req, timeout=60).read()
        if len(blob) < 500:
            print('TOO SMALL', fn); continue
        open(path, 'wb').write(blob)
        print('dl', fn, len(blob))
        time.sleep(0.5)
    except Exception as e:
        print('DL FAIL', fn, e)

# json
for p in prods:
    if p['product_name'] in MAP:
        p['image_path'] = MAP[p['product_name']]
        p['image_source'] = SRC[os.path.basename(MAP[p['product_name']])]
        p['manufacturer'] = ''
        p['verification_status'] = 'verified'
json.dump(data, open(os.path.join(ROOT, 'product_catalogue.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)

# js
js_path = os.path.join(ROOT, 'js', 'product-catalogue.js')
h = open(js_path, encoding='utf-8').read()
i = h.find('"rideau store": [')
j = h.find('\n    ],', i)
block = h[i:j]
cnt = 0
for p in prods:
    name = p['product_name']
    if name not in MAP: continue
    esc = json.dumps(name, ensure_ascii=False)
    pat = '"name": ' + esc + ',\n            "image": ""'
    if pat in block:
        block = block.replace(pat, '"name": ' + esc + ',\n            "image": ' + json.dumps(MAP[name]), 1)
        cnt += 1
    else:
        print('JS NO MATCH:', name)
h = h[:i] + block + h[j:]
open(js_path, 'w', encoding='utf-8').write(h)
print('js updated:', cnt)

man = {fn: {'source': SRC[fn], 'image_url': IMGS[fn]} for fn in sorted(IMGS)}
json.dump(man, open(os.path.join(IMGDIR, '_sources.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('done')
