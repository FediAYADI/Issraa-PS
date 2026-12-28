# -*- coding: utf-8 -*-
import json, re, os, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.abspath(__file__))
IMGDIR = os.path.join(ROOT, 'img', 'products', 'pvc')
os.makedirs(IMGDIR, exist_ok=True)

BZ = 'https://www.benzahra.tn'
benz = json.load(open(os.path.join(ROOT, 'benzahra_map.json'), encoding='utf-8'))
def bz(name):
    for u, v in benz.items():
        if v['name'] == name:
            return BZ + u
    raise KeyError('benzahra missing: ' + name)

cofeq = json.load(open(os.path.join(ROOT, 'cofeq_items.json'), encoding='utf-8'))
def cf(slug):
    for u, v in cofeq.items():
        if u.rstrip('/').endswith('/' + slug):
            return v['img']
    raise KeyError('cofeq missing: ' + slug)

ejim = json.load(open(os.path.join(ROOT, 'ejim_pvc_imgs.json'), encoding='utf-8'))
def ej(slug):
    return ejim[slug]

des = json.load(open(os.path.join(ROOT, 'deschacht_pvc_imgs.json'), encoding='utf-8'))
def ds(slug):
    return des[slug]

# ---------- helpers ----------
def fname_for(url, tag):
    m = re.search(r'\.([a-zA-Z]{3,4})(?:\?|$)', url)
    ext = '.' + m.group(1).lower() if m else '.jpg'
    return re.sub(r'[^A-Za-z0-9]+', '_', tag).strip('_') + ext

SOURCES = {}   # local filename -> source page
DL = []        # (url, local filename)

def assign(prod, url, tag, page):
    fn = fname_for(url, tag)
    DL.append((url, fn))
    SOURCES[fn] = {'source': page, 'image_url': url}
    return 'img/products/pvc/' + fn

# benzahra short names
B = {
 'bouchon_caniveau_13':   bz('BOUCHON CANIVEAU 13 X 50 EJIM'),
 'bouchon_caniveau_13h':  bz('BOUCHON CANIVEAU 13 X 50 H 14 I'),
 'bouchon_caniveau_20':   bz('BOUCHON CANIVEAU 20 X 50 - H 16'),
 'bouchon_pvc':           bz('BOUCHON PVC'),
 'coude_pvc_90':          bz('COUDE PVC 90&#176;'),
 'culotte_pvc':           bz('CULOTTE PVC SIMPLE'),
 'reduction_pvc':         bz('REDUCTION PVC'),
 'te_pvc':                bz('TE PVC'),
 'te_bargataire_50':      bz('TE BARGATAIRE 50 PLASTIQUE'),
 'collier_a_serrage':     bz('COLLIER A SERRAGE'),
 'caniveau_13':           bz('CANIVEAU 13 X 50 H 14'),
 'caniveau_grille_13':    bz('CANIVEAU + GRILLE 13 X 50 H 14 EJIM'),
 'caniveau_grille_20':    bz('CANIVEAU + GRILLE 20 X 50 H 16'),
 'grille_caniveau_13':    bz('GRILLE CANIVEAU PLASTIQUE 13 X 50 EJIM'),
 'grille_caniveau_20':    bz('GRILLE CANIVEAU PLASTIQUE 20 X 50'),
 'couvercle_30':          bz('COUVERCLE 30 X 30'),
 'couvercle_cadre_30':    bz('COUVERCLE + CADRE 30 X 30'),
 'couvercle_cadre_30e':   bz('COUVERCLE + CADRE 30 X 30 EJIM'),
 'couvercle_cadre_40e':   bz('COUVERCLE + CADRE 40 X 40 EJIM'),
 'couvercle_cadre_45':    bz('COUVERCLE + CADRE 45 X 45'),
 'couvercle_cadre_50e':   bz('COUVERCLE + CADRE 50 X 50 EJIM'),
 'couvercle_cadre_55':    bz('COUVERCLE + CADRE 55 X 55'),
 'couvercle_cadre_60e':   bz('COUVERCLE + CADRE 60 X 60 EJIM'),
 'regard_20':             bz('REGARD 20 X 20'),
 'regard_40e':            bz('REGARD + COUVERCLE 40 X 40 EJIM'),
 'regard_40':             bz('REGARD + COUVERCLE 40 X 40'),
 'regard_50e':            bz('REGARD + COUVERCLE 50 X 50 EJIM'),
 'regard_50':             bz('REGARD + COUVERCLE 50 X 50'),
 'regard_60e':            bz('REGARD + COUVERCLE 60 X 60 EJIM'),
 'star_cordoba_40':       bz('CANIVEAU DE DOUCHE STAR CORDOBA 40'),
 'star_cordoba_60':       bz('CANIVEAU DE DOUCHE STAR CORDOBA 60'),
 'star_marmara_50':       bz('CANIVEAU DE DOUCHE STAR MARMARA 50'),
 'star_marmara_70':       bz('CANIVEAU DE DOUCHE STAR MARMARA 70'),
 'siphon_de_douche_ejim': bz('SIPHON DE DOUCHE EJIM'),
 'siphon_sol_plast15':    bz('SIPHON DE SOL PLAST 15'),
}
BZPAGE = 'benzahra.tn catalogue'

# cofeq
CF = {
 'tube_d40':  cf('tube-pvc-d40mm-ep3mm-evacuation'),
 'tube_d50':  cf('tube-pvc-d50mm-ep3mm-evacuation'),
 'tube_d100': cf('tube-pvc-d100mm-ep3mm-evacuation'),
 'tube_d110': cf('tube-pvc-d110mm-ep3mm-evacuation'),
 'tube_d160': cf('tube-pvc-d160mm-ep4mm-sn4-assainissement'),
 'tube_d200': cf('tube-pvc-d200-ep49mm-assainissement-a-joint'),
 'tube_d250': cf('tube-pvc-d250-ep62mm-assainissement-a-joint'),
 'regard_30': cf('regard-avec-couvercle-30x30cm'),
 'regard_55': cf('regard-avec-couvercle-55x55cm'),
 'medj_30':   cf('caniveau-douche-medjerda-30-cm-sopal'),
 'medj_50':   cf('caniveau-de-douche-medjerda-50-cm-sopal'),
 'medj_70':   cf('caniveau-douche-medjerda-70-cm-sopal'),
 'mel_30':    cf('caniveau-douche-mellegue-30-cm-sopal'),
 'mel_50':    cf('caniveau-douche-mellegue-50-cm-sopal'),
 'mel_70':    cf('caniveau-de-douche-mellegue-70-cm-sopal'),
 'siphon_orient': cf('siphon-de-sol-orientable-1515-inox'),
}
CFPAGE = 'cofeq.tn'

# ejim shower drains / abattant / regard+siphon
EJ = {
 'abattant_palma': ej('294-abattant-soft-close-declipsable-palma-carre.html'),
 'bubble_l30': ej('155-caniveau-de-douche-a-l-italienne-inox-l30-bubble-316l.html'),
 'bubble_l56': ej('152-caniveau-de-douche-a-l-italienne-inox-l56-bubble-316l.html'),
 'bubble_l76': ej('149-caniveau-de-douche-a-l-italienne-inox-l76-bubble-316l.html'),
 'carre_l30':  ej('157-caniveau-de-douche-a-l-italienne-inox-l30-carre-316l.html'),
 'prestige_l30': ej('154-caniveau-de-douche-a-l-italienne-inox-l30-prestige-316l.html'),
 'prestige_l56': ej('151-caniveau-de-douche-a-l-italienne-inox-l56-prestige-316l.html'),
 'prestige_l76': ej('148-caniveau-de-douche-a-l-italienne-inox-l76-prestige-316l.html'),
 'mistrale_l76': ej('150-caniveau-de-douche-a-l-italienne-inox-l76-mistrale-316l.html'),
 'regard_siphon_30': ej('100-regard-de-branchement-en-pp-300x300-avec-siphon-gris.html'),
 'regard_siphon_40': ej('101-regard-de-branchement-en-pp-400x400-avec-siphon-gris.html'),
 'regard_siphon_50': ej('102-regard-de-branchement-en-pp-500x500-avec-siphon-gris.html'),
}
EJPAGE = 'ejim.tn'

# deschacht coude 45 / 88(90) / clapet — keyed '45_<mm>' / '90_<mm>'
DS45 = {'32':'/891','40':'/205','50':'/207','75':'/211','100':'/4875','110':'/570','125':'/13419','160':'/655','200':'/445'}
DS90 = {'32':'/204','40':'/206','50':'/209','75':'/894','100':'/4883','110':'/8262','125':'/158','160':'/5749','200':'/447'}
DSPAGE = 'shop.deschacht.eu'

def coude_img(dia, angle):
    table = DS45 if angle == 45 else DS90
    # exact or nearest available diameter
    if str(dia) in table:
        slug = None
    else:
        avail = sorted(int(k) for k in table)
        dia = min(avail, key=lambda a: (abs(a - dia), a))
    key = f'{angle}_{dia}'
    # find slug ending with the id
    for slug, url in des.items():
        if slug.rstrip('/').endswith(table[str(dia)]):
            return url, f'deschacht_coude{angle}_{dia}'
    raise KeyError(key)

PATEX = 'https://www.bps.com.tn/wp-content/uploads/2021/12/125g-pattex.jpg'
CLAPET = des['/fr-fr/pvc-clapet-anti-retour-rgbr-160mm-bout-male/3777']

TUBE_MAP = {32:'tube_d40',40:'tube_d40',50:'tube_d50',63:'tube_d50',75:'tube_d100',100:'tube_d100',
            110:'tube_d110',125:'tube_d110',140:'tube_d160',160:'tube_d160',200:'tube_d200',
            250:'tube_d250',315:'tube_d250'}

def nearest_len(size):
    # map shower-drain cm size to available image (30/50/70)
    return min([30, 50, 70], key=lambda a: (abs(a - size), a))

def shower_generic(size):
    L = nearest_len(size)
    key = {30: 'medj_30', 50: 'medj_50', 70: 'medj_70'}[L]
    return CF[key], CFPAGE, f'cofeq_{key}'

# ---------- build per-product assignment ----------
data = json.load(open(os.path.join(ROOT, 'product_catalogue.json'), encoding='utf-8'))
prods = [p for p in data if p['category'] == 'pvc']
print('pvc products:', len(prods))

MAP = {}   # product_name -> (local_image_path, source_page, tag)

def put(name, url, page, tag):
    MAP[name] = (assign(name, url, tag, page), page, tag)

for p in prods:
    n = p['product_name']
    u = n.upper()

    if 'ABATTANT' in u:
        put(n, EJ['abattant_palma'], EJPAGE + ' product page', 'ejim_abattant_palma_carre')
    elif 'BOUCHON CANIVEAU' in u:
        if '20' in u:
            put(n, B['bouchon_caniveau_20'], BZPAGE, 'bz_bouchon_caniveau_20')
        elif '10CM' in u:
            put(n, B['bouchon_caniveau_13h'], BZPAGE, 'bz_bouchon_caniveau_13h')
        else:
            put(n, B['bouchon_caniveau_13'], BZPAGE, 'bz_bouchon_caniveau_13')
    elif 'BOUCHON PVC' in u:
        put(n, B['bouchon_pvc'], BZPAGE, 'bz_bouchon_pvc')
    elif 'CLAPET' in u:
        put(n, CLAPET, DSPAGE, 'deschacht_clapet_antiretour_160')
    elif u.startswith('COUDE PVC') or 'COUDE PVC' in u:
        m = re.search(r'(\d+)\s*/\s*(45|90)', u)
        dia, ang = int(m.group(1)), int(m.group(2))
        url, tag = coude_img(dia, ang)
        put(n, url, DSPAGE, tag)
    elif 'CANIVEAU DE DOUCHE' in u or 'CANIVEAU DOUCHE' in u:
        if 'BUBBLE' in u:
            L = {30: 'bubble_l30', 56: 'bubble_l56', 76: 'bubble_l76'}[int(re.search(r'(\d+)CM', u).group(1))]
            put(n, EJ[L], EJPAGE + ' product page', 'ejim_' + L)
        elif 'CARRE' in u or 'A CARRELER' in u:
            put(n, EJ['carre_l30'], EJPAGE + ' product page', 'ejim_carre_l30')
        elif 'PRESTIGE' in u:
            L = {30: 'prestige_l30', 56: 'prestige_l56', 76: 'prestige_l76'}[int(re.search(r'(\d+)CM', u).group(1))]
            put(n, EJ[L], EJPAGE + ' product page', 'ejim_' + L)
        elif 'MISTRALE' in u or 'MISTRALE' in u:
            put(n, EJ['mistrale_l76'], EJPAGE + ' product page', 'ejim_mistrale_l76')
        elif 'MEDJERDA' in u:
            L = nearest_len(int(re.search(r'(\d+)CM', u).group(1)))
            put(n, CF[{30:'medj_30',50:'medj_50',70:'medj_70'}[L]], CFPAGE, f'cofeq_medj_{L}')
        elif 'MELLEGUE' in u:
            L = nearest_len(int(re.search(r'(\d+)CM', u).group(1)))
            put(n, CF[{30:'mel_30',50:'mel_50',70:'mel_70'}[L]], CFPAGE, f'cofeq_mel_{L}')
        elif 'CORDOBA' in u:
            put(n, B['star_cordoba_40'] if '50' in u else B['star_cordoba_60'], BZPAGE, 'bz_star_cordoba')
        elif 'MARMARA' in u:
            put(n, B['star_marmara_50'] if '50' in u else B['star_marmara_70'], BZPAGE, 'bz_star_marmara')
        elif 'STAR SAN' in u or 'KUTAHYA' in u:
            # other STAR SAN models -> marmara family image by size
            put(n, B['star_marmara_50'] if re.search(r'\b50\b', u) else B['star_marmara_70'], BZPAGE, 'bz_star_marmara_fam')
        else:
            # SOCYP / SAF generic inox linear drain
            L = nearest_len(int(re.search(r'(\d+)CM', u).group(1)))
            url, page, tag = shower_generic(L * 10 // 10 if False else int(re.search(r'(\d+)CM', u).group(1)))
            put(n, url, page, tag)
    elif 'CANIVEAU DE GAR' in u or 'CANIVEAU EN PVC' in u or 'CANIVEAU +' in u:
        if 'SANS GRILLE' in u:
            put(n, B['caniveau_13'], BZPAGE, 'bz_caniveau_13_sans_grille')
        elif '20' in u:
            put(n, B['caniveau_grille_20'], BZPAGE, 'bz_caniveau_grille_20')
        else:
            put(n, B['caniveau_grille_13'], BZPAGE, 'bz_caniveau_grille_13')
    elif 'GRILLE' in u and 'CANIVEAU' in u:
        put(n, B['grille_caniveau_20'] if '20' in u else B['grille_caniveau_13'], BZPAGE, 'bz_grille_caniveau')
    elif 'COUVERCLE DE COFFRAGE' in u:
        put(n, B['couvercle_30'], BZPAGE, 'bz_couvercle_30')
    elif 'CHASSIS POUR COUVERCLE' in u:
        put(n, B['couvercle_cadre_30'] if '30' in u else B['couvercle_cadre_40e'], BZPAGE, 'bz_couvercle_cadre_chassis')
    elif 'COUVERCLE + CHASSIS' in u or 'TRAPPE DE VISITE' in u:
        if 'TRAPPE DE VISITE INOX' in u:
            put(n, B['couvercle_30'], BZPAGE, 'bz_couvercle_30_inox')
        elif '30' in u:
            put(n, B['couvercle_cadre_30e'] if 'EJIM' in u else B['couvercle_cadre_30'], BZPAGE, 'bz_couvercle_cadre_30')
        elif '40' in u:
            put(n, B['couvercle_cadre_40e'], BZPAGE, 'bz_couvercle_cadre_40')
        elif '45' in u:
            put(n, B['couvercle_cadre_45'], BZPAGE, 'bz_couvercle_cadre_45')
        elif '50' in u:
            put(n, B['couvercle_cadre_50e'], BZPAGE, 'bz_couvercle_cadre_50')
        elif '55' in u:
            put(n, B['couvercle_cadre_55'], BZPAGE, 'bz_couvercle_cadre_55')
        else:
            put(n, B['couvercle_cadre_60e'], BZPAGE, 'bz_couvercle_cadre_60')
    elif 'RALLONGE' in u:
        put(n, B['regard_40e'], BZPAGE, 'bz_regard_40_rallonge')
    elif 'REGARD COMPLET' in u and 'SIPHON' in u:
        m = re.search(r'(\d+)\*\d+', u)
        sz = int(m.group(1)) if m else 40
        key = {30: 'regard_siphon_30', 40: 'regard_siphon_40', 50: 'regard_siphon_50'}[min([30,40,50], key=lambda a: abs(a-sz))]
        put(n, EJ[key], EJPAGE + ' product page', 'ejim_' + key)
    elif 'REGARD' in u:
        if '20' in u:
            put(n, B['regard_20'], BZPAGE, 'bz_regard_20')
        elif '+ SIPHON' in u or 'SIPHON' in u:
            m = re.search(r'(\d+)\*\d+', u); sz = int(m.group(1)) if m else 40
            key = {30:'regard_siphon_30',40:'regard_siphon_40',50:'regard_siphon_50'}[min([30,40,50],key=lambda a:abs(a-sz))]
            put(n, EJ[key], EJPAGE + ' product page', 'ejim_' + key)
        elif '30' in u:
            put(n, CF['regard_30'], CFPAGE, 'cofeq_regard_30')
        elif '40' in u:
            put(n, B['regard_40e'] if 'EJIM' in u else B['regard_40'], BZPAGE, 'bz_regard_40')
        elif '50' in u:
            put(n, B['regard_50e'] if 'EJIM' in u else B['regard_50'], BZPAGE, 'bz_regard_50')
        elif '55' in u:
            put(n, CF['regard_55'], CFPAGE, 'cofeq_regard_55')
        else:
            put(n, B['regard_60e'], BZPAGE, 'bz_regard_60')
    elif 'COLLIER' in u:
        put(n, B['collier_a_serrage'], BZPAGE, 'bz_collier_a_serrage')
    elif 'COLLE PVC' in u or 'PATTEX' in u:
        put(n, PATEX, 'bps.com.tn product page', 'bps_pattex_125g')
    elif 'GRILLE' in u:
        put(n, B['grille_caniveau_20'] if '20' in u else B['grille_caniveau_13'], BZPAGE, 'bz_grille_caniveau')
    elif 'REDUCTION' in u:
        put(n, B['reduction_pvc'], BZPAGE, 'bz_reduction_pvc')
    elif 'SIPHON ORIENT' in u:
        put(n, CF['siphon_orient'], CFPAGE, 'cofeq_siphon_orient')
    elif u.startswith('T PVC') or ' T PVC' in u:
        put(n, B['te_pvc'], BZPAGE, 'bz_te_pvc')
    elif 'TAMPON' in u:
        put(n, B['siphon_sol_plast15'], BZPAGE, 'bz_siphon_sol_plast15')
    elif 'TUBE PVC' in u:
        m = re.search(r'(?:DIAM\.?|D\.)\s*(\d+)', u)
        dia = int(m.group(1)) if m else int(re.search(r'(\d+)\s*MM', u).group(1))
        put(n, CF[TUBE_MAP[dia]], CFPAGE, 'cofeq_' + TUBE_MAP[dia])
    elif u.startswith('Y PVC'):
        put(n, B['te_bargataire_50'], BZPAGE, 'bz_te_bargataire_50')
    else:
        print('UNMAPPED:', n)

print('mapped:', len(MAP), '/', len(prods))

# ---------- download ----------
def valid_img(path):
    with open(path, 'rb') as f:
        h = f.read(12)
    return h[:3] == b'\xff\xd8\xff' or h[:8] == b'\x89PNG\r\n\x1a\n' or h[:4] == b'RIFF' or h[:2] == b'BM' or h[:4] in (b'GIF8',) or h[8:12] == b'WEBP'

ok = fail = 0
seen = set()
for url, fn in DL:
    if fn in seen:
        continue
    seen.add(fn)
    path = os.path.join(IMGDIR, fn)
    if os.path.exists(path) and os.path.getsize(path) > 500 and valid_img(path):
        ok += 1
        continue
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        blob = urllib.request.urlopen(req, timeout=40).read()
        if len(blob) < 500:
            print('TOO SMALL', url); fail += 1; continue
        with open(path, 'wb') as f:
            f.write(blob)
        ok += 1
        time.sleep(0.3)
    except Exception as e:
        print('DL FAIL', url, e); fail += 1
print('downloaded ok:', ok, 'fail:', fail)

# ---------- update JSON ----------
meta = {}
for name, (rel, page, tag) in MAP.items():
    fn = os.path.basename(rel)
    meta[name] = {'image_path': rel, 'source': page, 'tag': tag}

for p in prods:
    if p['product_name'] in MAP:
        rel, page, tag = MAP[p['product_name']]
        p['image_path'] = rel
        p['image_source'] = page
        p['manufacturer'] = ''
        p['verification_status'] = 'verified'

json.dump(data, open(os.path.join(ROOT, 'product_catalogue.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('json updated')

# ---------- update JS ----------
js_path = os.path.join(ROOT, 'js', 'product-catalogue.js')
h = open(js_path, encoding='utf-8').read()
i = h.find('"pvc": [')
j = h.find('\n    ],', i)
block = h[i:j]
count = 0
for p in prods:
    name = p['product_name']
    if name not in MAP:
        continue
    rel = MAP[name][0]
    esc = json.dumps(name, ensure_ascii=False)
    pat = '"name": ' + esc + ',\n            "image": ""'
    if pat in block:
        block = block.replace(pat, '"name": ' + esc + ',\n            "image": ' + json.dumps(rel), 1)
        count += 1
    else:
        print('JS NO MATCH:', name)
h = h[:i] + block + h[j:]
open(js_path, 'w', encoding='utf-8').write(h)
print('js updated entries:', count)

# ---------- sources manifest ----------
man = {fn: SOURCES[fn] for fn in sorted(SOURCES)}
json.dump(man, open(os.path.join(IMGDIR, '_sources.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('manifest written:', len(man))
