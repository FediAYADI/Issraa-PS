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

# fix corrupted page fields
fixpage = {
 'img/products/outillage/tq_4249rou1-roue-pour-brouette-20mm.jpg': 'roue-pour-brouette',
 'img/products/outillage/tq_serre-cable-galvanise-certifie.jpg': 'serre-cable-galvanise-certifie-57574',
 'img/products/outillage/tq_mini-pelle-de-jardin-tolsen.jpg': 'mini-pelle-de-jardin-tolsen-60375',
 'img/products/outillage/tq_rav14t-rateau-14-dents-uyustools.jpg': 'rav14t-rateau-14-dents-uyustools-61224',
}
for k, sub in fixpage.items():
    u = slug_url(sub)
    if u and k in sources:
        sources[k]['page'] = u
        print('fixed page', k)

# handles (MANCHE*)
handle_codes = [c for c in fams.get('manche', []) if 'MINI' not in prods[c]['product_name'].upper()]
fetch('man-2-manche-bois', handle_codes)
# mini tools
for c in fams.get('manche', []):
    n = prods[c]['product_name'].upper()
    if 'MINI' in n:
        if 'PELLE' in n: fetch('mini-pelle-de-jardin', [c])
        elif 'RATEAU' in n: fetch('rav14t-rateau', [c])
        elif 'FOURCHE' in n: fetch('fourche-de-jardin', [c])
# FOURCHE fam
fetch('fourche-de-jardin', fams.get('fourche', []))
# super glue
for c in fams.get('colle', []):
    if 'SUPER GLUE' in prods[c]['product_name'].upper():
        fetch('tube-colle-super-glue', [c])
# corde -> bagages
fetch('cordes-bagages', fams.get('corde', []))
# rouleau bulles
fetch('papier-bulles', fams.get('rouleau_bulles', []))

json.dump(assign, open('out_assign.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sources, open('out_sources_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
missing = [(c, p) for c, p in assign.items() if p and not os.path.exists(p)]
print('assigned', len(assign), 'missing', len(missing))
for m in missing[:15]: print('MISS', m)
un = [prods[c]['product_name'] for c in prods if c not in assign]
print('unassigned', len(un))
for n in un: print('  -', n)
