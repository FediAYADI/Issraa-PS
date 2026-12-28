# -*- coding: utf-8 -*-
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

assign = json.load(open('out_assign.json', encoding='utf-8'))
sources = json.load(open('out_sources_raw.json', encoding='utf-8'))

d = json.load(open('product_catalogue.json', encoding='utf-8'))
items = d if isinstance(d, list) else d.get('products') or []

name2code = {}
count = 0
for p in items:
    if p.get('category') != 'outillage':
        continue
    code = p.get('code')
    rel = assign.get(code, '')
    if rel:
        p['image_path'] = rel
        p['image'] = rel
        p['image_source'] = sources.get(rel, {}).get('page', '')
        p['verification_status'] = 'verified'
        count += 1
    else:
        p['image_path'] = ''
        p['image'] = ''
    name2code[p['product_name']] = rel

json.dump(d, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('json updated, imaged:', count)

# --- sync js block ---
js_path = 'js/product-catalogue.js'
js = open(js_path, encoding='utf-8').read()
start = js.find('"outillage": [')
assert start != -1
# find matching closing bracket of the array
bstart = js.find('[', start)
depth = 0
end = bstart
for i in range(bstart, len(js)):
    if js[i] == '[': depth += 1
    elif js[i] == ']':
        depth -= 1
        if depth == 0:
            end = i
            break
block = js[bstart:end+1]

def repl(m):
    name = m.group(1)
    img = name2code.get(name, '')
    esc = img.replace('\\', '\\\\').replace('"', '\\"')
    return '"name": "%s",\n            "image": "%s"' % (name.replace('"', '\\"'), esc)

newblock, n = re.subn(r'"name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*""', lambda m: repl(m), block)
print('js entries replaced:', n)
js = js[:bstart] + newblock + js[end+1:]
open(js_path, 'w', encoding='utf-8').write(js)

# --- sources manifest ---
man = {}
for rel, meta in sources.items():
    fn = rel.rsplit('/', 1)[-1]
    man[fn] = meta.get('page', '')
json.dump(man, open('img/products/outillage/_sources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('manifest files:', len(man))

# --- verify ---
missing = [p['product_name'] for p in items if p.get('category') == 'outillage' and p.get('image_path') and not os.path.exists(p['image_path'])]
print('missing files:', len(missing), missing[:10])
imaged = sum(1 for p in items if p.get('category') == 'outillage' and p.get('image_path'))
print('outillage total:', sum(1 for p in items if p.get('category') == 'outillage'), 'imaged:', imaged)
