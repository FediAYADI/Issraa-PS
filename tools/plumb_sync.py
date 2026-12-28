# -*- coding: utf-8 -*-
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

m1 = json.load(open('plumb_map.json', encoding='utf-8'))
m2 = json.load(open('plumb_map2.json', encoding='utf-8'))
merged = dict(m1)
merged.update(m2)  # pass2 overrides

prods = json.load(open('product_catalogue.json', encoding='utf-8'))
n = 0
for p in prods:
    if p.get('category') != 'plomberie':
        continue
    hit = merged.get(p['product_name'])
    if hit:
        fn = os.path.basename(hit['file'])
        path = os.path.join('img/products/plomberie', fn)
        if not os.path.exists(path):
            print('MISSING FILE', p['product_name'], fn); continue
        p['image_path'] = hit['file']
        p['image'] = hit['file']
        p['image_source'] = hit.get('page', 'unknown')
        p['manufacturer'] = hit.get('manu', 'SOPAL')
        p['verification_status'] = 'verified'
        n += 1

json.dump(prods, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# sync JS: reload module text and rebuild entries for plomberie
js = open('js/product-catalogue.js', encoding='utf-8').read()
byname = {p['product_name']: p for p in prods if p.get('category') == 'plomberie'}
def repl(mo):
    name, img = mo.group(1), mo.group(2)
    try:
        nm = json.loads(name)
    except Exception:
        return mo.group(0)
    p = byname.get(nm)
    if p is None:
        return mo.group(0)
    newimg = json.dumps(p.get('image') or '')
    if newimg != img:
        return '{ "name": ' + name + ', "image": ' + newimg + ' }'
    return mo.group(0)
js2 = re.sub(r'\{ "name": ("(?:[^"\\]|\\.)*"), "image": ("(?:[^"\\]|\\.)*") \}', repl, js)
open('js/product-catalogue.js', 'w', encoding='utf-8').write(js2)

# sources manifest
srcs = {}
for hit in merged.values():
    srcs[hit['file']] = {'image': hit['img'], 'page': hit.get('page')}
json.dump(srcs, open('img/products/plomberie/_sources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('applied', n)
