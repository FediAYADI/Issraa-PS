# -*- coding: utf-8 -*-
import json, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

d = json.load(open('product_catalogue.json', encoding='utf-8'))
ps = [p for p in d if p['category'] == 'sika']
urls = json.load(open('gbr_products_sitemap.json'))
slugs = {}
for u in urls:
    s = u.rstrip('/').split('/')[-1].replace('.html', '')
    if s and s != 'products':
        slugs[s] = u

UNITS = set('''SEAU SAC BIDON FUT KIT CART POCHE TUBE FLACON BOITE DOSE ROUL RLX LE ML PI VI
TN AB ABC BH BHR ES BLANC GRIS NOIR ROUGE TRANSPARENT CRISTAL CLEAR WHITE BEIGE
NATURE PREMIX DURABILITE FONDATION ENDUIT MULTIUSE REP WATER PLUG FIRE RESIST EXTERIEUR
LEVEL SCELLEMENT CALAGE BG CERAMIC INJECTION COLLE MORTIER LP COMBIFLEX IMPREGNATION
ANTI FISSURES DOSE KG GR ML LARGEUR PARE BRISE DRIVE NEW BLACK GO FIXE SANITAIRE
TAPES MULTIPLUS POOL AC MULTI DEGRISEUR BOIS DECAPANT CIMENT ANTIDERAPANT PROTECTEUR
TOUT EN UN PROTECTION FINITION ETANCHEITE PRIMER PU STOP AQUA MONOMAX RAGREAGE
CUVELAGE RESERVOIR IMPERMEABILISATION REPARATION COMP A B M K C W SOLO TANK PRO FC UV
DC EXTR GRAB CRYSTAL JOINT CLEAN GROUT EPOXYGROUT CHAPDUR FIBRE FIBERNET FIBRES METAL
VEGETAL CIM CRETE HD UCS CRYL HM DECAP DECOR DHER DUR COMBIFLEX FASTFIX FILL FLEX
FLOOR GARD POOLCOAT GROUTE IGOLFLEX IMPER MUR DRY FINISH INJECTOCREAM SILICONE
VISCO CRETE KRONO TEMPO BOND LATEX LITE MAXTACK MENT MONO TOP MULTI SEAL POWER PRIM
REP SCREED TAPES SEPAROL SHIELD SWELL WALL WRAP WT ACTIVATEUR ANCHORFIX ANTISOL
E WATERBAR V FB D PVC P ALU BOOM FR BV CARBODUR S MM LM'''.split())

def tokens(name):
    u = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().upper()
    u = re.sub(r'\([^)]*\)', ' ', u)
    toks = [t for t in re.split(r'[^A-Z0-9]+', u) if t]
    # cut at first packaging/color token
    out = []
    for t in toks:
        tl = t.lower()
        if tl in UNITS:
            break
        out.append(tl)
    return out

def cands_for(name):
    tk = tokens(name)
    res = []
    # full
    if tk: res.append('-'.join(tk))
    # progressive prefixes
    for n in range(len(tk) - 1, 0, -1):
        res.append('-'.join(tk[:n]))
    return res

hits = {}
for p in ps:
    found = None
    for c in cands_for(p['product_name']):
        # normalize: gbr slugs like sikaflex-221, sikadur-42
        if c in slugs:
            found = slugs[c]; break
        # try with 'sika' variants already included in name
    if found:
        hits[p['product_name']] = found

print(len(hits), 'matched')
for k, v in list(hits.items())[:60]:
    print(k[:60], '->', v.split('/')[-1])
json.dump(hits, open('sika_gbr_match.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
