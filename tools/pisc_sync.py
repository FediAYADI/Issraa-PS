# -*- coding: utf-8 -*-
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FOLDER = 'img/products/piscine'

name2file = {
    'ANTI-ALGUE DIAQUAT 15 / DIASA - BIDON 5L': 'ANTI_ALGUE_DIAQUAT_15_DIASA_5L.jpg',
    'ALGICIDE LIQUIDE ALGO - POOLSTAR / L': 'ALGICIDE_LIQUIDE_ALGO_POOLSTAR_20L.jpg',
    'ALGIQUAT PREMIUM / BIDON 5L - APLIPOOL': 'ALGIQUAT_PREMIUM_APLIPOOL.png',
    'ANTI-ALGUES ALGOTREAT - POOLSTAR 05L': 'ANTI_ALGUES_ALGOTREAT_POOLSTAR_05L.jpg',
    'BROSSE DE PAROIE COURBEE - 45CM': 'BROSSE_DE_PAROIE_COURBEE_45CM.jpg',
    'DIACLOR GR 90 BLUE / DIASA - SEAU 05 KG': 'DIACLOR_GR_90_BLUE_DIASA.jpg',
    'DIACLOR PS MULTI BLUE / DIASA - 1 KG/05GAL. 200GR': 'DIACLOR_PS_MULTI_BLUE_DIASA.jpg',
    'CHLORE CHOC STABILISE GRANULE - POOLSTAR': 'CHLORE_CHOC_STABILISE_GRANULE_POOLSTAR.jpg',
    'CHLORE CHOC STABILISE GRANULE - POOLSTAR 5KG': 'CHLORE_CHOC_STABILISE_GRANULE_POOLSTAR_5KG.jpg',
    'CHLORE CHOC STABILISE GRANULE - DULINE PRO 5KG': 'CHLORE_CHOC_STABILISE_GRANULE_DULINE_PRO_5KG.jpg',
    'CHLORE MULTIFONCTION EN GALET - POOLSTAR 5KG': 'CHLORE_MULTIFONCTION_EN_GALET_POOLSTAR_5KG.jpg',
    'EPUISETTE DE SURFACE - SHARK SERIES': 'EPUISETTE_DE_SURFACE_SHARK_SERIES.jpg',
    'EPUISETTE DE SURFACE - BLEUE': 'EPUISETTE_DE_SURFACE_BLEUE.jpg',
    'EPUISETTE DE FOND - SHARK SERIES': 'EPUISETTE_DE_FOND_SHARK_SERIES.jpg',
    'FLOCULANT PACK FLOCK - APLIPOOL': 'FLOCULANT_PACK_FLOC_APLIPOOL.png',
    'FLOCULANT DIAFLOC / DIASA - BIDON 5L': 'FLOCULANT_DIAFLOC_DIASA_5L.png',
    'FLOCULANT LIQUIDE NET PRO - POOLSTAR 5L': 'FLOCULANT_LIQUIDE_NET_PRO_POOLSTAR_5L.jpg',
    'FLOCULANT LIQUIDE SUPER-FLOC - POOLSTAR / L': 'FLOCULANT_LIQUIDE_SUPER_FLOC_POOLSTAR_20L.jpg',
    'TURKQUA POLURETHANE GLACE - KIT 6KG': 'TURKQUA_PU_GLACE_KIT.jpg',
    'TURKQUA POLURETHANE GLACE - KIT 15KG': 'TURKQUA_PU_GLACE_KIT.jpg',
    'MANCHE TELESCOPIQUE EN ALU. 0.8MM 2*2.40M': 'MANCHE_TELESCOPIQUE_EN_ALU_0_8MM_2_2_40M.jpg',
    'MANCHE TELESCOPIQUE EN ALU. -  2*2.50M': 'MANCHE_TELESCOPIQUE_EN_ALU_2_2_50M.jpg',
    'MULTICHLOR TABLETS 05 ACTIONS - APLIPOOL': 'MULTICHLOR_TABLETS_5ACTIONS.jpg',
    'MULTICHLOR TABLETS 05 ACTIONS / KG - APLIPOOL': 'MULTICHLOR_TABLETS_5ACTIONS.jpg',
    'MULTICHLOR TABLETS 10 ACTIONS - APLIPOOL': 'MULTICHLOR_TABLETS_10ACTIONS_APLIPOOL.png',
    'MULTICHLOR TABLETS 10 ACTIONS / KG - APLIPOOL': 'MULTICHLOR_TABLETS_10ACTIONS_APLIPOOL.png',
    'REGULATEUR PH+ SOLIDE APLIPOOL - SEAU 8KG': 'INCREMENTADOR_PH_SOLIDE_APLIPOOL.png',
    'REGULATEUR PH- - POOLSTAR / KG': 'REGULATEUR_PH_POOLSTAR_KG.jpg',
    'REDUCTEUR PH- EN POUDRE - POOLSTAR 5KG': 'REDUCTEUR_PH_EN_POUDRE_POOLSTAR_5KG.jpg',
    'REGULATEUR PH- SOLIDE APLIPOOL - SEAU 8KG': 'MINORADOR_PH_SOLIDE_APLIPOOL.png',
    'SEL EN PASTILLES HAUTE PURETE SAC 25KG IMP': 'SEL_PASTILLES_APLIPOOL.png',
    'SUPERCHLOR GRANULE SUPER - APLIPOOL': 'SUPERCHLOR_GRANULE_SUPER_APLIPOOL.jpg',
    'APLIPOOL': 'SUPERCHLOR_GRANULE_SUPER_APLIPOOL.jpg',
    'SUPERCHLOR TABLETS ANTIMOUSTIQUE - APLIPOOL': 'SUPERCHLOR_TABLETS_AMQ_APLIPOOL.png',
    'SUPERCHLOR TABLETS ANTIMOUSTIQUE / KG - APLIPOOL': 'SUPERCHLOR_TABLETS_AMQ_APLIPOOL.png',
    'TEST EN KIT BASIC PH & CL - 20CC': 'TEST_EN_KIT_BASIC_PH_CL_20CC.jpg',
    'TETE DE BALAIS TRIANGULAIRE': 'TETE_DE_BALAIS_TRIANGULAIRE.jpg',
    'TETE DE BALAIS XL FLEXIBLE': 'TETE_DE_BALAIS_XL_FLEXIBLE.jpg',
}

# per-file source metadata (page used)
SRC = {}
for mf in ['_ps_sources.json', '_diasa_sources.json', '_apli_sources.json']:
    p = os.path.join(FOLDER, mf)
    if os.path.exists(p):
        for fn, meta in json.load(open(p, encoding='utf-8')).items():
            SRC[fn] = meta.get('page', '')
SRC['ALGIQUAT_PREMIUM_APLIPOOL.png'] = 'https://micblau.com/pdfs/fichas/algicida-premium.pdf'
SRC['MULTICHLOR_TABLETS_10ACTIONS_APLIPOOL.png'] = 'https://showroom.aseppi.es/wp-content/uploads/2023/11/Aplicor-catalogo.pdf'
SRC['SUPERCHLOR_TABLETS_AMQ_APLIPOOL.png'] = 'https://showroom.aseppi.es/wp-content/uploads/2023/11/Aplicor-catalogo.pdf'
SRC['MINORADOR_PH_SOLIDE_APLIPOOL.png'] = 'https://showroom.aseppi.es/wp-content/uploads/2023/11/Aplicor-catalogo.pdf'
SRC['INCREMENTADOR_PH_SOLIDE_APLIPOOL.png'] = 'https://showroom.aseppi.es/wp-content/uploads/2023/11/Aplicor-catalogo.pdf'
SRC['FLOCULANT_PACK_FLOC_APLIPOOL.png'] = 'https://showroom.aseppi.es/wp-content/uploads/2023/11/Aplicor-catalogo.pdf'
SRC['SEL_PASTILLES_APLIPOOL.png'] = 'https://showroom.aseppi.es/wp-content/uploads/2023/11/Aplicor-catalogo.pdf'

d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = [p for p in d if p.get('category') == 'piscine']
count = 0
missing = []
used_files = set()
for p in prods:
    fn = name2file.get(p['product_name'])
    if not fn:
        continue
    rel = 'img/products/piscine/' + fn
    if not os.path.exists(rel):
        missing.append(rel); continue
    p['image_path'] = rel
    p['image'] = rel
    p['image_source'] = SRC.get(fn, '')
    p['verification_status'] = 'verified'
    used_files.add(fn)
    count += 1

# warn on products whose exact name not in map
unmapped = [p['product_name'] for p in prods if not p.get('image_path')]
print('imaged:', count, '/', len(prods))
print('blank:', unmapped)
print('missing files:', missing)

json.dump(d, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# --- js sync ---
js_path = 'js/product-catalogue.js'
js = open(js_path, encoding='utf-8').read()
start = js.find('"piscine": [')
if start == -1:
    start = js.find('"piscine"')
    print('WARN no "piscine": [ found')
b = js.find('[', start)
dep = 0; end = b
for i in range(b, len(js)):
    if js[i] == '[': dep += 1
    elif js[i] == ']':
        dep -= 1
        if dep == 0: end = i; break
blk = js[b:end+1]
lookup = {p['product_name']: p['image_path'] for p in prods if p.get('image_path')}
pat = re.compile(r'("name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*")((?:[^"\\]|\\.)*)(")')
n = [0]
def repl(m):
    name = m.group(2).replace('\\"', '"')
    img = lookup.get(name)
    if img:
        n[0] += 1
        return m.group(1) + img + m.group(4)
    return m.group(0)
new = pat.sub(repl, blk)
js = js[:b] + new + js[end+1:]
open(js_path, 'w', encoding='utf-8').write(js)
print('js entries filled:', n[0])

# --- manifest ---
man = {}
for fn in used_files:
    man[fn] = {'page': SRC.get(fn, ''), 'file': 'img/products/piscine/' + fn}
json.dump(man, open(os.path.join(FOLDER, '_sources.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('manifest:', len(man))
