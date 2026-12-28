# -*- coding: utf-8 -*-
import json, re, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pb = [p for p in prods if p.get('category') == 'plomberie']
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"plomberie"')
end = js.find('"polyestere"', start)
seg = js[start:end]

def unesc(s):
    return s.replace('\\"', '"').replace("\\'", "'").replace('\\\\', '\\')

entries = {}
for m in re.finditer(r'"name": "((?:[^"\\]|\\.)*)",\s*\n\s*"image": "([^"]*)"', seg):
    entries[unesc(m.group(1))] = m.group(2)

print('js entries', len(entries), 'json products', len(pb))
mis = []
for p in pb:
    want = p.get('image') or ''
    got = entries.get(p['product_name'])
    if got is None:
        mis.append(('NOENTRY', p['product_name']))
    elif got != want:
        mis.append(('DIFF', p['product_name'], got, want))
print('mismatches', len(mis))
for x in mis[:20]: print(' ', x)
missing = [p['image_path'] for p in pb if p.get('image_path') and not os.path.exists(p['image_path'])]
print('missing files', len(missing))
im = sum(1 for p in pb if p.get('image_path'))
print('imaged', im, '/', len(pb))
