# -*- coding: utf-8 -*-
import json, re, os, sys, glob
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
h = open('js/product-catalogue.js', encoding='utf-8').read()
blocks = re.findall(r'"([^"]+)":\s*\[(.*?)\n    \]', h, re.S)
print('js categories:', len(blocks))
jsmap = {}
for cat, body in blocks:
    entries = re.findall(r'\{\s*"name":\s*("(?:[^"\\]|\\.)*"),\s*"image":\s*("(?:[^"\\]|\\.)*")\s*\}', body)
    jsmap[cat] = {json.loads(n): json.loads(i) for n, i in entries}
    print(cat, len(jsmap[cat]))
json.dump(jsmap, open('jsmap_tmp.json', 'w', encoding='utf-8'), ensure_ascii=False)
data = json.load(open('head_cat.json', encoding='utf-8'))
man = {}
for f in glob.glob('img/products/*/_*.json'):
    cat = f.replace(os.sep, '/').split('/')[-2]
    try:
        man.setdefault(cat, {}).update(json.load(open(f, encoding='utf-8')))
    except Exception:
        pass
im = 0
for p in data:
    cat = p['category']; name = p['product_name']
    img = jsmap.get(cat, {}).get(name, '')
    if img:
        p['image_path'] = img; im += 1
        fn = os.path.basename(img.replace(os.sep, '/'))
        mm = man.get(cat, {})
        src = ''
        if isinstance(mm, dict) and fn in mm:
            v = mm[fn]
            if isinstance(v, dict):
                src = v.get('source') or v.get('image_url') or ''
            else:
                src = str(v)
        p['image_source'] = src
        p['manufacturer'] = p.get('manufacturer', '') or ''
        p['verification_status'] = 'verified'
    else:
        p['image_path'] = p.get('image_path', '')
json.dump(data, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('rebuilt json, imaged entries:', im)
