# -*- coding: utf-8 -*-
import json, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BS = chr(92); Q = chr(34)

d = json.load(open('product_catalogue.json', encoding='utf-8'))
want = {p['product_name']: p.get('image_path', '') for p in d
        if p.get('category') == 'outillage' and Q in p['product_name']}
print(want)

def esc(s):
    return s.replace(BS, BS + BS).replace(Q, BS + Q)

# 0-based indices of the 4 corrupted name lines, in catalogue order
order = [
    'BROSSE NETT. MONOBROSSE B/N/R/V 17"',
    'CLEF A MOLETTE 300 ACEM - 12"',
    'DISQUE BOIS 6" - DIAM.115',
    'PLATEAU MONOBROSSE A-071- 17"',
]
idxs = [6901, 7049, 7133, 7969]

lines = open('js/product-catalogue.js', encoding='utf-8').read().split('\n')
for idx, name in zip(idxs, order):
    assert '"name"' in lines[idx], (idx, lines[idx])
    assert '"image"' in lines[idx + 1], (idx, lines[idx + 1])
    lines[idx] = '            "name": "' + esc(name) + '",'
    lines[idx + 1] = '            "image": "' + want[name] + '"'
    print('set', idx, name, '->', want[name])
open('js/product-catalogue.js', 'w', encoding='utf-8').write('\n'.join(lines))
