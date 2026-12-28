# -*- coding: utf-8 -*-
import json, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BS = chr(92); Q = chr(34)
js = open('js/product-catalogue.js', encoding='utf-8').read()

d = json.load(open('product_catalogue.json', encoding='utf-8'))
want = {p['product_name']: p.get('image_path', '') for p in d
        if p.get('category') == 'outillage' and Q in p['product_name']}

def esc(s):
    return s.replace(BS, BS + BS).replace(Q, BS + Q)

# work line by line
lines = js.split('\n')
for i, l in enumerate(lines):
    for name, img in want.items():
        target = '"name": "' + esc(name) + '",'
        if target in l or (BS + Q in l and any(frag in l for frag in ['B/N/R/V', 'ACEM - 12', 'DISQUE BOIS 6', 'A-071-'])):
            # rebuild name line + next image line
            lines[i] = '            "name": "' + esc(name) + '",'
            if '"image"' in lines[i+1]:
                lines[i+1] = '            "image": "' + img + '"'
            print('fixed line', i, name)
js = '\n'.join(lines)
open('js/product-catalogue.js', 'w', encoding='utf-8').write(js)
