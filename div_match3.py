# -*- coding: utf-8 -*-
import json, os, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FOLDER = 'img/products/divers'
d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = [p for p in d if p.get('category') == 'divers']

def norm(s, stripx=False):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper()
    s = re.sub(r'(\d)[Xx*](\d)', r'\1\2', s)
    s = re.sub(r'[^A-Z0-9]+', '', s)
    if stripx:
        s = s.replace('X', '')
    return s

def stem(f):
    return re.sub(r'\.(jpe?g|png|webp|avif|gif)$', '', f, flags=re.I)

referenced = set()
for p in prods:
    f = p.get('image_path', '')
    if f:
        referenced.add(f.rsplit('/', 1)[-1])

files = [f for f in sorted(os.listdir(FOLDER))
         if os.path.isfile(os.path.join(FOLDER, f)) and not f.startswith('_') and f not in referenced]

blank = [p for p in prods if not p.get('image_path')]

# files not yet used by pass1/2 map
used = set(json.load(open('div_manual_map.json', encoding='utf-8')).keys())
remaining_files = [f for f in files if f not in used]

# candidate: named files only (skip lop_/tq_/numeric assets)
named = [f for f in remaining_files if not re.match(r'^(lop2?_|tq2?_|lop_|tq_)\d', f)]
print('remaining named files:', len(named))
for f in named: print('   ?', f)

print()
print('--- pass3 proposals (strip X) ---')
props = []
for f in named:
    nf = norm(stem(f), stripx=True)
    if len(nf) < 10: continue
    cands = []
    for p in blank:
        kp = norm(p['product_name'], stripx=True)
        if kp == nf or (len(nf) >= 10 and (nf in kp or kp in nf)):
            cands.append((len(kp), p))
    if cands:
        cands.sort(key=lambda x: -x[0])
        p = cands[0][1]
        # ambiguity check
        amb = [c[1]['product_name'] for c in cands[1:3]]
        props.append((f, p['product_name'], amb))
        print(f'{f}\n    -> {p["product_name"]}   code={p["code"]}' + (f'   ALT:{amb}' if amb else ''))

json.dump([(f, p['product_name']) for f, p, _ in [(a,b,c) for a,b,c in props]], open('div_pass3.json','w'), ensure_ascii=False)
