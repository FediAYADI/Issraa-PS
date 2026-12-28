# -*- coding: utf-8 -*-
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BS = chr(92); Q = chr(34)
js = open('js/product-catalogue.js', encoding='utf-8').read()
fixes = [
    ('B/N/R/V 17' + BS + BS + Q + Q, 'B/N/R/V 17' + BS + Q),
    ('ACEM - 12' + BS + BS + Q + Q, 'ACEM - 12' + BS + Q),
    ('DISQUE BOIS 6' + BS + BS + Q + Q + ' - DIAM.115', 'DISQUE BOIS 6' + BS + Q + ' - DIAM.115'),
    ('A-071- 17' + BS + BS + Q + Q, 'A-071- 17' + BS + Q),
]
for a, b in fixes:
    if a in js:
        js = js.replace(a, b); print('fixed', a[:30])
    else:
        print('NOTFOUND', a[:40])

d = json.load(open('product_catalogue.json', encoding='utf-8'))
want = {p['product_name']: p.get('image_path', '') for p in d
        if p.get('category') == 'outillage' and Q in p['product_name']}
print(want)

def esc(s):
    return s.replace(BS, BS + BS).replace(Q, BS + Q)

for name, img in want.items():
    pat = '"name": "' + esc(name) + '",\\n            "image": "[^"]*"'
    new = '"name": "' + esc(name) + '",\\n            "image": "' + img + '"'
    js2 = re.sub(pat, new, js, count=1)
    print(name, '->', 'OK' if js2 != js else 'FAIL', img)
    js = js2

open('js/product-catalogue.js', 'w', encoding='utf-8').write(js)
