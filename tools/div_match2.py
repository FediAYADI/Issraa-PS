# -*- coding: utf-8 -*-
import json, os, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FOLDER = 'img/products/divers'
d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = [p for p in d if p.get('category') == 'divers']

def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper()
    s = re.sub(r'(\d)[Xx*](\d)', r'\1\2', s)   # 70x2 -> 702
    s = re.sub(r'[^A-Z0-9]+', '', s)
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
pnorm = {}
for p in blank:
    pnorm.setdefault(norm(p['product_name']), []).append(p)
# also index by product code stripped? add code-based key
blank_by_code = {p['code']: p for p in blank}

matched = {}
used = set()

# pass 1: exact alnum match
for f in files:
    nf = norm(stem(f))
    if nf in pnorm and pnorm[nf]:
        p = pnorm[nf].pop(0)
        matched[f] = p; used.add(f)

# pass 2: containment (min len 10) - file norm inside product norm or vice versa
for f in files:
    if f in used: continue
    nf = norm(stem(f))
    if len(nf) < 10: continue
    best = None
    for key, plist in pnorm.items():
        if not plist or len(key) < 10: continue
        if nf in key or key in nf:
            if best is None or len(key) > len(best[0]):
                best = (key, plist)
    if best:
        p = best[1].pop(0)
        matched[f] = p; used.add(f)

print('matched', len(matched), 'of blank', len(blank))
# save mapping
out = {f: {'code': p['code'], 'name': p['product_name']} for f, p in matched.items()}
json.dump(out, open('div_manual_map.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

still_blank = [p['product_name'] for p in blank if p['code'] not in {m['code'] for m in matched.values()}]
print('still blank', len(still_blank))
for n in still_blank: print('  -', n)

unmatched_named = [f for f in files if f not in used and not re.match(r'^(lop2_x|tq_\d|lop_\d)', f)]
print('unmatched non-lop/tq files', len(unmatched_named))
for f in unmatched_named[:60]: print('   ?', f)
