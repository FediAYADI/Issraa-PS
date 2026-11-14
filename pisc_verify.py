# -*- coding: utf-8 -*-
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
d = json.load(open('product_catalogue.json', encoding='utf-8'))
pisc = [p for p in d if p.get('category') == 'piscine']
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"piscine": ['); b = js.find('[', start); dep = 0; end = b
for i in range(b, len(js)):
    if js[i] == '[': dep += 1
    elif js[i] == ']':
        dep -= 1
        if dep == 0: end = i; break
blk = js[b:end+1]
pat = re.compile(r'"name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*"((?:[^"\\]|\\.)*)"')
ent = pat.findall(blk)
jmap = {n.replace('\\"', '"'): i for n, i in ent}
mism = [p['product_name'] for p in pisc if jmap.get(p['product_name'], '') != p.get('image_path', '')]
print('js entries', len(ent), 'imaged', sum(1 for _, i in ent if i), 'mismatches', len(mism), mism[:5])
