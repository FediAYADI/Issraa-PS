# -*- coding: utf-8 -*-
import json, re, sys, os, requests
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = 'img/products/peinture'
os.makedirs(OUT, exist_ok=True)
s = requests.Session(); s.headers['User-Agent'] = 'Mozilla/5.0'

lop = json.load(open('peint_lop.json', encoding='utf-8'))

def lop_img(keyfrag):
    for u, v in lop.items():
        if keyfrag in u:
            return v['card_img'], 'https://www.outilparfait.com' + u
    return None, None

def fn_for(url, prefix):
    base = url.rsplit('/', 1)[-1].split('?')[0]
    base = re.sub(r'[^A-Za-z0-9._-]', '_', base)
    return prefix + '_' + base

def get(url, fn):
    path = os.path.join(OUT, fn)
    if os.path.exists(path) and os.path.getsize(path) > 2500:
        return path
    try:
        r = s.get(url, timeout=40)
        if r.status_code == 200 and len(r.content) > 2500:
            open(path, 'wb').write(r.content)
            return path
        print('DLFAIL', url, r.status_code)
    except Exception as e:
        print('DLERR', url, str(e)[:60])
    return None

assign = {}   # code -> local rel path
sources = {}  # rel path -> {page,image}

def add(code, imgurl, page, tag):
    if not imgurl:
        print('NOIMG', code); return
    fn = fn_for(imgurl, tag)
    # avoid collisions with different urls
    path = get(imgurl, fn)
    if not path:
        return
    rel = 'img/products/peinture/' + os.path.basename(path)
    assign[code] = rel
    sources[rel] = {'page': page, 'image': imgurl}

d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = {p['code']: p for p in d if p.get('category') == 'peinture'}

# ---------- LOP tools ----------
LOP_MAP = {
    'PINCEAU PLAT UNIVERSEL': ('brosse-plate-universelle-1802', 'pinceau plat universel'),
    'PINCEAU PLAT M/BOIS': ('brosse-plate-41', 'pinceau plat bois'),
    'PINCEAU PLAT': ('brosse-plate-a-peindre-952', 'pinceau plat'),
    'PINCEAU ROND': ('brosse-a-tableau-ronde-998', 'pinceau rond'),
    'PINCEAU A RECHAMPIR': ('brosse-a-rechampir-170', 'pinceau a rechampir'),
    'JEUX DE PALETTE MASTIC': ('couteau-massif-481', 'couteau palette'),
    'CAMION RECTANGULAIRE': ('camion-rectangulaire-758', 'camion rectangulaire'),
    'ROULETTE COLLEUR': ('bac-plat-a-peindre-pm-789', 'bac a peindre'),
    'AUGE A LAVER': ('auge-plastique-noir-750', 'auge plastique'),
    'RECHARGE CLIPS': ('5-eco-recharge-parfaitbox-2689', 'eco-recharge'),
    'ROULEAU SCOTCH CREPE': ('masquage-crepe-lignes-courbes-4780', 'masquage crepe'),
    'ROULEAU MECHE FACADE': ('facade-meche-973', 'facade meche'),
    'ROULEAU LAQUE': ('laqueur-velours-963', 'laqueur velours'),
    'ROULEAU PEINTURE MOHAIR': ('laqueur-velour-193550', 'laqueur velour'),
    'ROULEAU ANTIGOUTTE': ('antigoutte-extra-866', 'antigoutte extra'),
    'ROULEAU RAVALEMENT': ('facades-1235', 'facade rouleau'),
    'TIGE POUR ROULEAU CLIPS': ('perche-clipsable-1483', 'perche clipsable'),
    'PAPIER ABRASIF IMPERMEABLE': ('abrasif-a-leau-1282', 'abrasif a leau'),
    'FEUILLE ABRASIF IMPERMEABLE': ('abrasif-a-leau-1282', 'abrasif a leau'),
    'PAPIER ABRASIF': ('abrasif-bois-et-peinture-1284', 'abrasif bois peinture'),
    'FEUILLE ABRASIF': ('abrasif-bois-et-peinture-1284', 'abrasif bois peinture'),
    'DISQUE AUTO AGRIP': None,  # technoquip below
}
for code, p in prods.items():
    n = p['product_name'].upper()
    for k, v in LOP_MAP.items():
        if k in n and v:
            img, page = lop_img(v[0])
            if img:
                add(code, img, page, 'lop')
            break

# ---------- Astral (akzonobel packshots) ----------
astral_pages = {}
for f in ['astral_products.json', 'astral_products2.json', 'astral_products3.json', 'astral_products4.json']:
    try:
        astral_pages.update(json.load(open(f, encoding='utf-8')))
    except Exception:
        pass
def ast(slug):
    v = astral_pages.get(slug)
    return (v['img'], v['page']) if v and v.get('img') else (None, None)
# also the 15 featured products on /fr/produits - refetch titles? use known slugs
ASTRAL_MAP = {
    'VINYLASTRAL': 'vinylastral',
    'ASTRALATEX': 'astralatex-mat',
    'REXOLITE': 'rexolite',
    'FORMOPRIM': 'formoprim',
    'PRIMOREX': 'primorex',
    'REXCIM': 'rexcim',
    'REXIME': 'rexcim',
    'TOUFAIT BLEU': 'toufait-cachet-bleu',
    'TOUFAIT ROUGE': 'toufait-cachet-rouge',
    'ENDUIT ASTRAL': 'enduit-astralatex',
    'P/H CELLUC': 'celluc',
}
for code, p in prods.items():
    n = p['product_name'].upper()
    if code in assign:
        continue
    for k, slug in ASTRAL_MAP.items():
        if k in n:
            img, page = ast(slug)
            if img:
                add(code, img, page, 'ast')
            break

# ---------- Sotunol ----------
SOT = {
    'SUPERLATEX1.jpg': 'https://www.sotunol.com/wp-content/uploads/2012/05/SUPERLATEX1.jpg',
    'Sotumail.jpg': 'https://www.sotunol.com/wp-content/uploads/2012/05/Sotumail.jpg',
    'Antirouille-Rouge-Brun.jpg': 'https://www.sotunol.com/wp-content/uploads/2012/05/Antirouille-Rouge-Brun.jpg',
    'Super-Diluant-Cellulosique.jpg': 'https://www.sotunol.com/wp-content/uploads/2012/05/Super-Diluant-Cellulosique.jpg',
    'Super-Sotuteinte-a-l-huile.jpg': 'https://www.sotunol.com/wp-content/uploads/2012/05/Super-Sotuteinte-a-l-huile.jpg',
}
SOT_PAGES = {
    'SUPERLATEX1.jpg': 'https://www.sotunol.com/peintures-a-leau/',
    'Sotumail.jpg': 'https://www.sotunol.com/laque-batiement-peintures-facades/sotumail-synthtique/',
    'Antirouille-Rouge-Brun.jpg': 'https://www.sotunol.com/enduit-impression-sous-couches/antirouille-rouge-brun/',
    'Super-Diluant-Cellulosique.jpg': 'https://www.sotunol.com/vernis-lazures-diluants/super-diluant-cellulosique/',
    'Super-Sotuteinte-a-l-huile.jpg': 'https://www.sotunol.com/teintes-en-phase-aqueuse-solvants/super-sotuteinte-a-lhuile/',
}
def sot(imgname):
    add_img = SOT[imgname]
    return add_img, SOT_PAGES[imgname]

SOT_RULES = [
    ('SUPERLATEX', 'SUPERLATEX1.jpg'),
    ('SOTUMAIL', 'Sotumail.jpg'),
    ('ANTIROUILLE', 'Antirouille-Rouge-Brun.jpg'),
    ('DILUANT CELLULOSIQUE', 'Super-Diluant-Cellulosique.jpg'),
    ('TEINTE', 'Super-Sotuteinte-a-l-huile.jpg'),
]
for code, p in prods.items():
    n = p['product_name'].upper()
    if code in assign:
        continue
    for k, imgname in SOT_RULES:
        if k in n:
            u, pg = sot(imgname)
            add(code, u, pg, 'sot')
            break

# ---------- Ripolin ----------
RIP = {
    'DILUANT CELLULOSIQUE': ('https://www.ripolin.tn/wp-content/uploads/2022/07/diluant-cel-ripolin-2-1.jpg', 'https://www.ripolin.tn/produit/diluant-cellulosique/'),
    'ESSENCE': ('https://www.ripolin.tn/wp-content/uploads/2022/07/essence-ripolin-2-1.jpg', 'https://www.ripolin.tn/produit/essence-de-therebenthine/'),
    'RIPALO': ('https://www.ripolin.tn/wp-content/uploads/2022/07/ripalo-v6-1.jpg', 'https://www.ripolin.tn/produit/ripalo/'),
    'RIPOVINYL': ('https://www.ripolin.tn/wp-content/uploads/2022/07/ripovinyl-v6-1.jpg', 'https://www.ripolin.tn/produit/ripovinyl/'),
    'RIPOLATEX': ('https://www.ripolin.tn/wp-content/uploads/2022/07/ripolatex-v6-1.jpg', 'https://www.ripolin.tn/produit/ripolatex/'),
    'RIPOPRET BLEU': ('https://www.ripolin.tn/wp-content/uploads/2022/07/ripopret-bleu-v3-1-1.jpg', 'https://www.ripolin.tn/produit/ripopret-bleu/'),
    'RIPOPRET ROUGE': ('https://www.ripolin.tn/wp-content/uploads/2022/07/ripopret-rouge-v3-1-1.jpg', 'https://www.ripolin.tn/produit/ripopret-rouge/'),
}
for code, p in prods.items():
    n = p['product_name'].upper()
    if code in assign:
        continue
    for k, (u, pg) in RIP.items():
        if k in n:
            add(code, u, pg, 'rip')
            break

# ---------- misc singles ----------
MISC = [
    ('11HYD40', 'https://www.quinexa.tn/21051-product_main/hydro-dc-40kg.jpg', 'https://www.quinexa.tn/fr/traitement-et-finition-mural/14967-hydro-dc-40kg.html'),
    ('11KED025', 'https://www.semin.com/modules/custom/import_product/images/SEM_338____.jpg', 'https://www.semin.com/produits/sol/ragr%C3%A9ages/kedoplan-3-fibre'),
    ('11AGR080', 'https://www.technoquip-tn.com/shop/disques-auto-agrippant-velcro-6-1-trous-o150-64194', 'tq'),
]
for code, u, pg in MISC:
    if code in prods and code not in assign:
        if pg == 'tq':
            # fetch tq page for og:image
            try:
                r = s.get(u, timeout=30)
                m = re.search(r'property="og:image"\s+content="([^"]+)"', r.text)
                img = m.group(1) if m else None
                add(code, img, u, 'tq')
            except Exception as e:
                print('TQERR', code, str(e)[:50])
        else:
            add(code, u, pg, 'misc')

json.dump(assign, open('peint_assign.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sources, open('peint_sources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
missing = [(c, p) for c, p in assign.items() if p and not os.path.exists(p)]
print('assigned', len(assign), 'missing', len(missing))
un = [prods[c]['product_name'] for c in prods if c not in assign]
print('unassigned', len(un))
for n in un: print('  -', n)
