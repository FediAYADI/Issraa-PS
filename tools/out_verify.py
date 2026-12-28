# -*- coding: utf-8 -*-
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BS = chr(92); Q = chr(34)
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"outillage": [')
bstart = js.find('[', start); depth = 0; end = bstart
for i in range(bstart, len(js)):
    if js[i] == '[': depth += 1
    elif js[i] == ']':
        depth -= 1
        if depth == 0: end = i; break
block = js[bstart:end+1]
names = re.findall(r'"name": "(.*?)",\s*\n\s*"image": "(.*?)"', block)
print('entries', len(names))
d = json.load(open('product_catalogue.json', encoding='utf-8'))
outs = [p for p in d if p.get('category') == 'outillage']
def unesc(s):
    return s.replace(BS + Q, Q).replace(BS + BS, BS)
mism = []
for i, (n, im) in enumerate(names):
    jn = outs[i]['product_name'] if i < len(outs) else '?'
    ji = outs[i].get('image_path', '') if i < len(outs) else '?'
    if unesc(n) != jn or im != ji:
        mism.append((i, n, jn, im, ji))
print('mismatches', len(mism))
for m in mism[:20]: print(m)
im = sum(1 for n, i2 in names if i2)
print('js imaged', im)
miss = [i2 for n, i2 in names if i2 and not os.path.exists(i2)]
print('missing files', len(miss), miss[:5])
