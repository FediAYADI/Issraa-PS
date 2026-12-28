import json, sys, os, re, hashlib
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = 'img/products/outillage'
os.makedirs(ROOT, exist_ok=True)

assign = json.load(open('out_assign.json', encoding='utf-8'))
sources = json.load(open('out_sources_raw.json', encoding='utf-8'))
fams = json.load(open('out_fams.json', encoding='utf-8'))

cat = json.load(open('product_catalogue.json', encoding='utf-8'))
products = [p for p in cat if p.get('category') == 'outillage']
pmap = {p['code']: p['product_name'] for p in products}
print('products', len(pmap))

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def slug_for(p):
    s = sources.get(p, {})
    return s.get('page', '').rsplit('/', 1)[-1]

def set_src(code, page, img):
    assign[code] = page
    sources[page] = {'page': page, 'image': img}

# fixes
FIXED = {
    'fourche-de-jardin-3-dents-60377': ('https://www.technoquip-tn.com/shop/fourche-de-jardin-3-dents-60377', None),
    'tls57506-fourche-de-jardin-3-dents-60377': ('https://www.technoquip-tn.com/shop/tls57506-fourche-de-jardin-3-dents-60377', None),
}
# resolve pages we will need
def find_page(slug):
    for p in sources:
        if slug in p:
            return p
    return None

handle_page = find_page('man-2-manche-bois-pour-lime')
mini_pelle = find_page('mini-pelle-de-jardin')
mini_rateau = find_page('rav14t-rateau-14-dents')
fourche_page = find_page('fourche-de-jardin-3-dents')
roue_page = find_page('roue-pour-brouette')
superglue = find_page('tube-colle-super-glue')
bagages = find_page('cordes-bagages')
sj_page = find_page('serre-joint-mecanicien')
sc_page = find_page('serre-cable-galvanise')
bub_page = find_page('rouleau-de-papier-bulles')
print('pages found:', bool(handle_page), bool(mini_pelle), bool(mini_rateau), bool(fourche_page), bool(roue_page), bool(superglue), bool(bagages), bool(sj_page), bool(sc_page), bool(bub_page))

manche_codes = [c for c in fams['manche']]
mini_codes = [c for c in manche_codes if 'MINI' in pmap[c]]
handle_codes = [c for c in manche_codes if 'MINI' not in pmap[c]]

if handle_page:
    for c in handle_codes: set_src(c, handle_page, sources[handle_page]['image'])
for c in mini_codes:
    n = pmap[c]
    if 'PELLE' in n and mini_pelle: set_src(c, mini_pelle, sources[mini_pelle]['image'])
    elif 'RATEAU' in n and mini_rateau: set_src(c, mini_rateau, sources[mini_rateau]['image'])
    elif 'FOURCHE' in n and fourche_page: set_src(c, fourche_page, sources[fourche_page]['image'])

# brouette fam: wheels -> roue-pour-brouette, coussin -> blank
for c in fams['brouette']:
    n = pmap[c]
    if 'ROUE' in n and roue_page:
        set_src(c, roue_page, sources[roue_page]['image'])
    elif 'COUSSINET' in n:
        assign.pop(c, None)

# serre split
for c in fams['serre']:
    n = pmap[c]
    if 'JOINT' in n and sj_page:
        set_src(c, sj_page, sources[sj_page]['image'])
    elif 'CABLE' in n and sc_page:
        set_src(c, sc_page, sources[sc_page]['image'])

# colle split
for c in fams['colle']:
    n = pmap[c]
    if 'SUPER GLUE' in n and superglue:
        set_src(c, superglue, sources[superglue]['image'])
    else:
        assign.pop(c, None)  # TANGIT/RATICOL - no honest image

# corde -> bagages
for c in fams['corde']:
    if bagages: set_src(c, bagages, sources[bagages]['image'])
    else: assign.pop(c, None)

# rouleau_bulles -> papier bulles
for c in fams['rouleau_bulles']:
    if bub_page: set_src(c, bub_page, sources[bub_page]['image'])
    else: assign.pop(c, None)

# blank known-bad
for f in ['boulon','chaine','baril','skimimer','roue_simple']:
    for c in fams.get(f, []):
        assign.pop(c, None)

# fourche -> jardin
for c in fams.get('fourche', []):
    if fourche_page: set_src(c, fourche_page, sources[fourche_page]['image'])

# write assign
json.dump(assign, open('out_assign.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sources, open('out_sources_raw.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('assigned', len(assign))
un=[pmap[c] for c in pmap if c not in assign]
print('unassigned', len(un))
for n in un: print('  -', n)
