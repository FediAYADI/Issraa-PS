# -*- coding: utf-8 -*-
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FOLDER = 'img/products/divers'
d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = [p for p in d if p.get('category') == 'divers']

# mapping: filename -> product_name (from pass1/2 + pass3 manual)
manual = json.load(open('div_manual_map.json', encoding='utf-8'))
name2file = {v['name']: f for f, v in manual.items()}
name2file.update({
    'CONTRE-CHASSIS SCRIGNO 1 VANTAIL - 60*2.10M*10.5CM': 'CONTRE-CHASSIS SCRIGNO 1 VANTAIL - 60x2.10Mx10.5CM.webp',
    'CONTRE-CHASSIS SCRIGNO 1 VANTAIL - 70*2.10M*10.5CM': 'CONTRE-CHASSIS SCRIGNO 1 VANTAIL - 70x2.10Mx10.5CM.jpg',
    'TEXIMPACT-FR 2M * 50M - SOPREMA': 'TEXIMPACT-FR 2Mx50M - SOPREMA.png',
    'URSA TERRAMUR KRAFT (12M2) - 2*10M*0.60M/45MM': 'URSA TERRAMUR KRAFT (12M2) - 2x10Mx0.60M_45MM.jpg',
})

count = 0
missing_files = []
for p in prods:
    fn = name2file.get(p['product_name'])
    if fn:
        rel = 'img/products/divers/' + fn
        if not os.path.exists(rel):
            missing_files.append(rel)
            continue
        p['image_path'] = rel
        p['image'] = rel
        p['image_source'] = 'user-provided'
        p['verification_status'] = 'verified'
        count += 1

json.dump(d, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('json updated, new imaged:', count, 'missing:', missing_files)

# --- sync js ---
js_path = 'js/product-catalogue.js'
js = open(js_path, encoding='utf-8').read()
start = js.find('"divers": [')
assert start != -1
bstart = js.find('[', start)
depth = 0; end = bstart
for i in range(bstart, len(js)):
    if js[i] == '[': depth += 1
    elif js[i] == ']':
        depth -= 1
        if depth == 0:
            end = i; break
block = js[bstart:end+1]

# build lookup by unescaped name
lookup = {}
for p in prods:
    if p.get('category') == 'divers' and p.get('image_path'):
        lookup[p['product_name']] = p['image_path']

n_rep = 0
def repl(m):
    global n_rep
    raw = m.group(1)
    name = raw.replace('\\"', '"').replace('\\\\', '\\')
    img = lookup.get(name)
    if not img:
        return m.group(0)
    esc = img.replace('\\', '\\\\').replace('"', '\\"')
    n_rep += 1
    return '"name": "%s",\n            "image": "%s"' % (raw, esc)

newblock = re.sub(r'"name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*""', repl, block)
js = js[:bstart] + newblock + js[end+1:]
open(js_path, 'w', encoding='utf-8').write(js)
print('js image fields filled:', n_rep)
