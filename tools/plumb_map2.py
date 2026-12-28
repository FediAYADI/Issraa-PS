# -*- coding: utf-8 -*-
import json, os, re, sys, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = os.path.abspath('img/products/plomberie')
os.makedirs(OUT, exist_ok=True)

cofeq = json.load(open('cofeq_items.json'))
def cf(slug):
    for u, v in cofeq.items():
        if u.rstrip('/').endswith('/' + slug):
            return v['img'], u
    return None, None

def tq(slug):
    m = re.search(r'-(\d+)$', slug)
    if not m: return None
    tid = m.group(1)
    return f'https://www.technoquip-tn.com/web/image/product.template/{tid}/image_1024', \
           f'https://www.technoquip-tn.com/shop/{slug}'

# name-key -> (url, page) ; keys matched as substrings of product_name.upper()
M = {}
def add(key, url, page):
    if url: M[key] = (url, page)

# ---- cofeq exact SOPAL/Aquaplast ----
add('COLLECTEUR INCLINE 10V', *cf('collecteur-incline-9-voies-20-27-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 2V', *cf('collecteur-incline-2-voies-20-27-e36-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 3V', *cf('collecteur-incline-3-voies-20-27-e36-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 4V', *cf('collecteur-incline-4-voies-20-27-e36-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 5V', *cf('collecteur-incline-5-voies-20-27-e36-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 6V 3/4', *cf('collecteur-incline-6-voies-20-27-e36-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 7V 3/4', *cf('collecteur-incline-7-voies-20-27-e36-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 8V', *cf('collecteur-incline-9-voies-20-27-pex16-bleu-sopal'))
add('COLLECTEUR INCLINE 6V 1', *cf('collecteur-incline-6-voies-26-34-pex16-e36-bleu-sopal'))
add('COLLECTEUR INCLINE 7V 1', *cf('collecteur-incline-7-voies-26-34-pex16-e36-bleu-sopal'))
add('BOUCHON COLLECTEUR 3/4 F', *cf('bouchon-collecteur-20-27-femelle-nickele-sopal'))
add('BOUCHON COLLECTEUR 3/4 M', *cf('bouchon-collecteur-laiton-nickele-20-27-male-sopal'))
add('VANNE BS GAZ 3/4', *cf('vanne-bs-gaz-3-4-avec-buse-22mm-sopal'))
add('VANNE BS GAZ 1/2', *cf('vanne-bs-gaz15-21-appliaue-b14-sopal'))
add('VANNE EQUERRE ECROU LIBRE F PEX', *cf('vanne-bs-equerre-ecrou-ecrou-libre-20-27-femelle-pex26-sopal'))
add('VANNE BS EQUERRE ECROU FOU', *cf('vanne-bs-equerre-ecrou-ecrou-libre-20-27-femelle-pex26-sopal'))
add('VANNE COUDE 3/4 F', *cf('vanne-coude-ecrou-libre-20-27-femelle-pex20-sopal'))
add('VANNE EQUERRE 3/4 F', *cf('vanne-bs-equerre-avec-buse-pour-multicouches-20-27-pex-20-sopal'))
add('VANNE BS 1/2MM', *cf('vanne-bs-15-21-pex16-a-visser-avec-papillon-rouge'))
add('VANNE A VISSER 20*3/4', *cf('vanne-20-27-pex20-a-visser-avec-papillon-sopal'))
add('BI-APPLIQUE A SERTIR PEX', *cf('biapplique-pex-16-a-sertir-sopal'))
add('RACCORD COUDE PEX 20-20', *cf('raccord-coude-pex-20-a-visser-sopal'))
add('RACCORD COUDE A SERTIR', *cf('raccord-coude-15-21-femelle-pex-16-a-sertir-sopal'))
add('RACCORD DROIT 1" 26 A SERTIR', *cf('raccord-droit-1-mal-pex-26-a-sertir-sopal'))
add('RACCORD DROIT A VISSER 1/2F PEX16', *cf('raccord-droit-15-21-femelle-pex16-a-visser-sopal'))
add('RACCORD DROIT A VISSER 1/2M PEX16', *cf('raccord-droit-pex16-a-visser-15-21-mal-sopal'))
add('RACCORD DROIT MF A VISSER', *cf('raccord-droit-a-visser-26x1femelle-sopal'))
add('TE PEX 16 A SERTIR', *cf('te-intermediaire-16-16-16-a-sertir-sopal'))
add('TE PEX 20 A VISSER', *cf('raccord-en-te-pex-20-a-visser-sopal'))
add('TE FILETE 3/4 FFF', *cf('te-laiton-filtee-26-34-femelle-sopal'))
add('TE REGLAGE RADIATEUR', *cf('te-de-reglage-mal-olive-pour-radiateur-sopal'))
add('TE RADIATEUR REGLABLE PEX', *cf('te-de-reglage-m-pex-16-a-visser-sopal'))
add('ROBINET RADIATEUR CUIVRE', *cf('robinet-radiateur-mal-olive-sopal'))
add('ROBINET RADIATEUR PEX', *cf('robinet-radiateur-male-pex-16-a-visser-sopal'))
add('RACCORD VIS ROSACE PEX', *cf('rosace-15-21-femelle-pex16-a-visser-sopal'))
add('ROBINET DE JARDIN 1/2" - SOPAL', *cf('robinet-jardin-15-21-papillon-chrome-sopal'))
add('SIPHON DE COUR PLAST 20/20', *cf('siphon-de-cour-15x15-plastique'))
add('SIPHON DE COUR PLAST 25/25', *cf('siphon-de-cour-25x25-plastique'))
add('SIPHON DE SOL ORIENT. INOX', *cf('siphon-de-sol-orientable-1515-inox'))
add('TE DE VIDAGE BI BAC', *cf('vidage-bi-bac-evier-2-bac-avec-trop-plein-anneau-sopal'))
add('CHAUFFE-BAIN OCEAN', *cf('chauffe-bain-10-l-gaz-bouteille-ocean'))
add('MULTICOUCHE 16 IPALPEX', *cf('tube-multicouche-16-ipalpex'))
add('MULTICOUCHE 16 STARPEX', *cf('tube-multicouche-16-starpex'))
add('MULTICOUCHE 20 IPALPEX', 'https://www.ipalpex.com/wp-content/uploads/2021/08/IPALPEX-PEX-AL-PEX.jpg', 'https://www.ipalpex.com/produits/')
add('MULTICOUCHE 26 IPALPEX', 'https://www.ipalpex.com/wp-content/uploads/2021/08/IPALPEX-PEX-AL-PEX.jpg', 'https://www.ipalpex.com/produits/')
add('MULTICOUCHE 20', 'https://www.ipalpex.com/wp-content/uploads/2021/08/IPALPEX-PEX-AL-PEX.jpg', 'https://www.ipalpex.com/produits/')
add('TUBE GORGE', 'https://www.ipalpex.com/wp-content/uploads/2021/08/Tube_gorge_p.jpg', 'https://www.ipalpex.com/produits/')
add('TUBE GRIS D11', 'https://www.ipalpex.com/wp-content/uploads/2021/08/Tube_gorge_p.jpg', 'https://www.ipalpex.com/produits/')

# ---- EJIM official ----
EJ = 'https://ejim.tn'
add('SIPHON DE DOUCHE ORIENTANLE 20X20 BUBBLE', f'{EJ}/400-large_default/caniveau-de-douche-inox-slim-orientable-l300-bubble-316l.jpg', f'{EJ}/salle-de-bain/158-caniveau-de-douche-inox-slim-orientable-l300-bubble-316l.html')
add('SIPHON DE DOUCHE ORIENTANLE 20X20 CARRE', f'{EJ}/112-large_default/caniveau-de-douche-inox-slim-orientable-l700-carre-316l.jpg', f'{EJ}/salle-de-bain/157-caniveau-de-douche-a-l-italienne-inox-l30-carre-316l.html')
add('SIPHON DE DOUCHE ORIENTANLE 20X20 PRESTIGE', f'{EJ}/138-large_default/caniveau-de-douche-a-l-italienne-inox-l30-prestige-316l.jpg', f'{EJ}/salle-de-bain/154-caniveau-de-douche-a-l-italienne-inox-l30-prestige-316l.html')
add('SIPHON EXTENSIBLE GORGE 33', f'{EJ}/67-large_default/siphon-extensible-o33.jpg', f'{EJ}/salle-de-bain')
add('SIPHON LAVABO 33', f'{EJ}/65-large_default/siphon-de-lavabo-11-4.jpg', f'{EJ}/salle-de-bain')
add('SIPHON DE SOL PLASTIC 25*25', f'{EJ}/678-large_default/siphon-de-sol-en-pvc-orientable-15x15-grille-inox.jpg', f'{EJ}/salle-de-bain')
add('SIPHON DE SOL ORIENT. PLASTIC', f'{EJ}/61-large_default/siphon-de-sol-en-pvc-orientable-blanc-12x12.jpg', f'{EJ}/salle-de-bain')

# ---- Technoquip ----
add('CUIVRE CLIM. PRE-ISOLE', *tq('tube-en-cuivre-pre-isole-cupex-gel-59819'))
for d in ['14','16','18','20','22']:
    add(f'COUDE EN CUIVRE - {d}', *tq('coude-cuivre-imp-58151'))
for d in ['12','16','18','20','22']:
    add(f'TE EN CUIVRE - {d}', *tq('te-cuivre-imp-58140'))
add('REDUCTION EN CUIVRE', *tq('reduction-cuivre-imp-58139'))
add('COUDE 3/4 NIKELE', *tq('coude-90deg-laiton-a-visse-ff-61697'))
add('TE FILETE 3/4', None, None)  # cofeq already
add('MAMELON 1" / 26', *tq('mamelon-egal-laiton-male-male-59064'))
add('MAMELON 3/4 LAITON', *tq('mamelon-egal-laiton-male-male-59064'))
add('MAMELON REDUIT', *tq('mamelon-reduit-laiton-male-male-59079'))
add('REDUCTION SPECIAL 26/20', *tq('mamelon-reduit-laiton-chrome-male-61701'))
add('CARTOUCHE FILTRE ANTI-BACTERIEN T33', *tq('713ban199-cartouche-pour-osmoseur-t33-61347'))
add('CARTOUCHE FILTRE CHARBON UDF', *tq('713rob30-cartouche-filtre-charbon-udf-10b-57850'))
add('CARTOUCHE FILTRE PP', *tq('713rob20-cartouche-filtre-pp-57851'))
add('KIT RECHARGE OSMOSEUR', *tq('713ban110-kit-charge-osmoseur-57846'))
add('MEMBRANE OSMOSEUR', *tq('713ban138-membrane-osmoseur-50g-57839'))
add('POMPE POUR OSMOSEUR', *tq('713ban804-osmose-bp-w-57855'))
add('OSMOSE A/POMPE', *tq('713ban804-osmose-bp-w-57855'))
add('FILTRE A EAU TRIPLE', *tq('713ban10-filtre-a-eau-simple-57842'))
add('POMPE IMMERGEE LEO', *tq('pompe-de-forage-toute-en-inox-4xrs-leo-61971'))
add('ROBINET DE JARDIN 1/2" - APEX', *tq('vanne-a-boisseau-spherique-090-58061'))
add('RACLOIR MENUISIER', *tq('sgs409-racloir-acier-58813'))
add('COUTEAU A COLLE 20', *tq('sgs20d10-couteau-a-colle-metallique-20cm-61001'))
add('COUTEAU A COLLE 25', *tq('sgs143-couteau-a-colle-plastique-58490'))
add('COUTEAU A COLLE MOSAIQUE', *tq('sgs143-couteau-a-colle-plastique-58490'))
add('TALOCHE DENTEE 7MM - 28', *tq('taloche-metallique-12x28-cm-63173'))
add('TALOCHE DENTEE 7MM - 27', *tq('taloche-metallique-12x28-cm-63173'))
add('TALOCHE DENTEE IPS 7MM', *tq('taloche-metallique-12x28-cm-63173'))
add('TALOCHE DENTEE IPS 6MM', *tq('taloche-metallique-12x28-cm-63173'))
add('TALOCHE INOX IPS - 50', *tq('taloche-metallique-valex-61890'))
add('TALOCHE PLATRE INOX', *tq('taloche-metallique-valex-61890'))
add('TALOCHE DENTEE INOX 50CM', *tq('taloche-metallique-valex-61890'))
add('TALOCHE GRAVITE INOX', *tq('taloche-metallique-valex-61890'))

prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pb = [p for p in prods if p.get('category') == 'plomberie' and not p.get('image_path')]

matched, missed = {}, []
for p in pb:
    n = p['product_name'].upper()
    hit = False
    for key, (url, page) in M.items():
        if key in n:
            if url: matched[p['product_name']] = (url, page)
            else: missed.append(p['product_name'])
            hit = True
            break
    if not hit:
        missed.append(p['product_name'])

def safe(s):
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')[:90]

mapping = {}
for name, (url, page) in matched.items():
    ext = '.png' if '.png' in url.lower() else '.jpg'
    fn = safe(name) + ext
    path = os.path.join(OUT, fn)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.technoquip-tn.com/'})
        data = urllib.request.urlopen(req, timeout=30).read()
        if len(data) < 2000:
            print('SMALL', name, len(data), url); continue
        open(path, 'wb').write(data)
        mapping[name] = {'file': 'img/products/plomberie/' + fn, 'img': url, 'page': page}
    except Exception as e:
        print('DLERR', name, e)

json.dump(mapping, open('plumb_map2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('matched', len(matched), 'downloaded', len(mapping))
print('--- still missing ---')
for nm in missed: print(' ', nm)
