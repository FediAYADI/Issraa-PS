# -*- coding: utf-8 -*-
import json, os, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FOLDER = 'img/products/divers'
d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = [p for p in d if p.get('category') == 'divers']

def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = s.upper()
    s = re.sub(r'[^A-Z0-9]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def stem(f):
    return re.sub(r'\.(jpe?g|png|webp|avif|gif)$', '', f, flags=re.I)

referenced = set()
for p in prods:
    f = p.get('image_path', '')
    if f:
        referenced.add(f.rsplit('/', 1)[-1])

files = [f for f in sorted(os.listdir(FOLDER))
         if os.path.isfile(os.path.join(FOLDER, f)) and not f.startswith('_') and f not in referenced]
print('candidate files', len(files))

blank = [p for p in prods if not p.get('image_path')]
print('blank products', len(blank))

# index products by normalized name
pnorm = {}
for p in blank:
    pnorm.setdefault(norm(p['product_name']), []).append(p)

matched = {}   # filename -> product code
used = set()
report = []

# pass 1: exact normalized match
for f in files:
    nf = norm(stem(f))
    # strip trailing size/color noise? try direct first
    if nf in pnorm and pnorm[nf]:
        p = pnorm[nf].pop(0)
        matched[f] = p['code']; used.add(f)
        continue

# pass 2: containment both ways
for f in files:
    if f in used: continue
    nf = norm(stem(f))
    best = None
    for key, plist in pnorm.items():
        if not plist: continue
        if nf == key or (len(nf) > 8 and nf in key) or (len(key) > 8 and key in nf):
            # prefer longest key
            if best is None or len(key) > len(best[0]):
                best = (key, plist)
    if best:
        p = best[1].pop(0)
        matched[f] = p['code']; used.add(f)
        report.append((f, p['product_name'], 'partial'))

for f, code in matched.items():
    pass

# show results
print('matched', len(matched))
for f, c in sorted(matched.items()):
    print(f'  {f}  ->  {[p["product_name"] for p in prods if p["code"]==c][0]}')

remaining = [f for f in files if f not in used]
print('unmatched files', len(remaining))
for f in remaining[:80]: print('   ?', f)
