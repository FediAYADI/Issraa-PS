# -*- coding: utf-8 -*-
import json, re, sys, requests, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = 'img/products/outillage'
assign = json.load(open('out_assign.json', encoding='utf-8'))
sources = json.load(open('out_sources_raw.json', encoding='utf-8'))
fams = json.load(open('out_fams.json', encoding='utf-8'))
d = json.load(open('product_catalogue.json', encoding='utf-8'))
items = d if isinstance(d, list) else d.get('products') or []
prods = {p['code']: p for p in items if p.get('category') == 'outillage'}
urls = json.load(open('tq_urls.json'))
slugs = {u.rsplit('/', 1)[-1]: u for u in urls}
s = requests.Session(); s.headers['User-Agent'] = 'Mozilla/5.0'
_ic = {}
def page_img(u):
    if u in _ic: return _ic[u]
    try:
        r = s.get(u, timeout=30)
        if r.status_code != 200: _ic[u] = None; return None
        for pat in [r'property="og:image"\s+content="([^"]+)"', r'itemprop="image"[^>]+src="([^"]+)"']:
            m = re.search(pat, r.text)
            if m: _ic[u] = m.group(1); return m.group(1)
    except Exception: pass
    _ic[u] = None; return None
def slug_url(substr):
    hits = [u for sl, u in slugs.items() if substr in sl]
    return hits[0] if hits else None
def fetch(sub, codes):
    u = slug_url(sub)
    if not u: print('NOURL', sub); return
    img = page_img(u)
    if not img: print('NOIMG', sub); return
    fn = 'tq_' + u.rsplit('/', 1)[-1].rsplit('-', 1)[0] + '.jpg'
    path = OUT + '/' + fn
    if not (os.path.exists(path) and os.path.getsize(path) > 2500):
        try:
            r = s.get(img, timeout=40)
            if r.status_code == 200 and len(r.content) > 2500:
                open(path, 'wb').write(r.content)
            else:
                print('DLFAIL', fn, r.status_code); return
        except Exception as e:
            print('DLERR', fn, str(e)[:60]); return
    rel = 'img/products/outillage/' + fn
    sources[rel] = {'page': u, 'image': img}
    for c in codes: assign[c] = rel
    print('ok', sub, '->', fn)

# pince serre-clips -> circlip pliers
clips = [c for c in fams.get('pince', []) if 'SERRE-CLIPS' in prods[c]['product_name'].upper()]
fetch('pinces-a-circlips', clips)
# mousse complexe -> PU foam can
mousse = [c for c in prods if 'MOUSSE COMPLEXEE' in prods[c]['product_name'].upper()]
fetch('mousse-polyurethane-750ml', mousse)
# cote boulanger -> plastic scraper
cote = [c for c in prods if 'COTE BOULANGERE' in prods[c]['product_name'].upper()]
fetch('grattoir-en-plastique', cote)
# chaine galvanisee -> lifting chain
ch = [c for c in prods if 'CHAINE GALVANISEE' in prods[c]['product_name'].upper()]
fetch('chaine-levage-acier', ch)
# roue simple -> wheelbarrow wheel
rw = [c for c in prods if 'ROUE SIMPLE' in prods[c]['product_name'].upper()]
fetch('roue-pour-brouette', rw)

json.dump(assign, open('out_assign.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sources, open('out_sources_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
missing = [(c, p) for c, p in assign.items() if p and not os.path.exists(p)]
print('assigned', len(assign), 'missing', len(missing))
un = [prods[c]['product_name'] for c in prods if c not in assign]
print('unassigned', len(un))
for n in un: print('  -', n)
