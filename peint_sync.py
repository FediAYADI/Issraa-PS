# -*- coding: utf-8 -*-
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BS = chr(92); Q = chr(34)

assign = json.load(open('peint_assign.json', encoding='utf-8'))
sources = json.load(open('peint_sources.json', encoding='utf-8'))

d = json.load(open('product_catalogue.json', encoding='utf-8'))
items = d if isinstance(d, list) else d.get('products') or []
name2img = {}
count = 0
for p in items:
    if p.get('category') != 'peinture':
        continue
    rel = assign.get(p.get('code'), '')
    if rel:
        p['image_path'] = rel
        p['image'] = rel
        p['image_source'] = sources.get(rel, {}).get('page', '')
        p['verification_status'] = 'verified'
        count += 1
    else:
        p['image_path'] = ''
        p['image'] = ''
    name2img[p['product_name']] = rel
json.dump(d, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('json imaged:', count)

js_path = 'js/product-catalogue.js'
js = open(js_path, encoding='utf-8').read()
start = js.find('"peinture": [')
assert start != -1
bstart = js.find('[', start)
depth = 0; end = bstart
for i in range(bstart, len(js)):
    if js[i] == '[': depth += 1
    elif js[i] == ']':
        depth -= 1
        if depth == 0: end = i; break
block = js[bstart:end+1]

def esc(s):
    return s.replace(BS, BS + BS).replace(Q, BS + Q)

# parse entries: {"name": "...", "image": "..."} possibly multiline
entries = re.findall(r'\{\s*"name":\s*"((?:[^"\\]|\\.)*)",\s*"image":\s*"((?:[^"\\]|\\.)*)"\s*\}', block)
print('js entries', len(entries))
newblock = block
n = 0
for name_esc, img_esc in entries:
    name = name_esc.replace(BS + Q, Q).replace(BS + BS, BS)
    img = name2img.get(name, '')
    old = '"name": "' + name_esc + '",\n            "image": "' + img_esc + '"'
    new = '"name": "' + esc(name) + '",\n            "image": "' + img + '"'
    if old in newblock:
        newblock = newblock.replace(old, new, 1); n += 1
    else:
        print('NOMATCH', name[:60])
js = js[:bstart] + newblock + js[end+1:]
open(js_path, 'w', encoding='utf-8').write(js)
print('replaced', n)

man = {}
for rel, meta in sources.items():
    man[rel.rsplit('/', 1)[-1]] = meta.get('page', '')
json.dump(man, open('img/products/peinture/_sources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('manifest', len(man))
missing = [p['product_name'] for p in items if p.get('category') == 'peinture' and p.get('image_path') and not os.path.exists(p['image_path'])]
print('missing files', len(missing), missing[:5])
