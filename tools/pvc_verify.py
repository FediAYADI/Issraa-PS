# -*- coding: utf-8 -*-
import json, re, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
h = open('js/product-catalogue.js', encoding='utf-8').read()
blocks = re.findall(r'"([^"]+)":\s*\[(.*?)\n    \]', h, re.S)
jsmap = {}
for cat, body in blocks:
    entries = re.findall(r'\{\s*"name":\s*("(?:[^"\\]|\\.)*"),\s*"image":\s*("(?:[^"\\]|\\.)*")\s*\}', body)
    jsmap[cat] = {json.loads(n): json.loads(i) for n, i in entries}
data = json.load(open('product_catalogue.json', encoding='utf-8'))
mm = []
for p in data:
    cat = p['category']
    if p['product_name'] in jsmap.get(cat, {}) and jsmap[cat][p['product_name']] != p.get('image_path', ''):
        mm.append((cat, p['product_name']))
print('categories', len(jsmap), 'mismatches', len(mm))
for m in mm[:20]:
    print(m)
allmiss = 0
for p in data:
    if p.get('image_path') and not os.path.exists(p['image_path']):
        allmiss += 1
        print('GLOBAL MISSING', p['category'], p['product_name'], p['image_path'])
print('global missing files:', allmiss)
for cat in ['pvc']:
    ps = [p for p in data if p['category'] == cat]
    print(cat, 'imaged', sum(1 for p in ps if p.get('image_path')), '/', len(ps))
