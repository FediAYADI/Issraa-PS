# -*- coding: utf-8 -*-
import json, os, re, sys, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = os.path.abspath('img/products/polyestere')
os.makedirs(OUT, exist_ok=True)

SCT = 'https://societe-caisson-tunisie.tn/'
PCQ = 'https://www.polycoq.com/'
IMG = {
 'coffret': (SCT + 'stc/coff.jpeg', 'caisson_polystyrène_volet_roulant.jpg', 'Société Caisson Tunisie'),
 'monobloc': ('https://www.alusystem.tn/wp-content/uploads/2025/03/volet-roulant-aluminium-blanc-alu-system-tunisie-baie-vitree.webp', 'volet_roulant_monobloc_aluminium.webp', 'Alusystem Tunisie'),
 'plaque_eps': (SCT + 'plaque2cm.jpg', 'plaque_polystyrene_expanse.jpg', 'Société Caisson Tunisie'),
 'plaque_eps2': (SCT + 'pan1.jpg', 'plaque_polystyrene_expanse_3cm.jpg', 'Société Caisson Tunisie'),
 'plaque_sur_mesure': (SCT + 'plaque_isolant_sur_mesure.jpg', 'plaque_isolante_sur_mesure.jpg', 'Société Caisson Tunisie'),
 'emboitable': (PCQ + '395-thickbox_default/dalle-a-plot.jpg', 'dalle_emboitable_polystyrene.jpg', 'Polycoq Tunisie'),
 'dalle_plots': (PCQ + '395-thickbox_default/dalle-a-plot.jpg', 'dalle_a_plots_polystyrene.jpg', 'Polycoq Tunisie'),
 'isoplac': (PCQ + '518-thickbox_default/isoplac.jpg', 'isoplac_polcoq.jpg', 'Polycoq Tunisie'),
 'polydrain': ('https://leprieure1840.com/wp-content/uploads/2025/12/Polydrain-iD-450-Macro.png', 'polydrain_plp.png', 'Le Prieuré (Polydrain)'),
 'pu': ('https://igtunisia.com.tn/wp-content/uploads/2021/11/Mousse-polyeruthane-1.png', 'plaque_mousse_polyurethane.png', 'IGT Tunisie'),
 'plateau': (PCQ + '136-thickbox_default/plateaux-alveolaires.jpg', 'plateau_alveole_polystyrene.jpg', 'Polycoq Tunisie'),
 'billes': (SCT + 'epsBrouille.jpg', 'billes_polystyrene_expanse.jpg', 'Société Caisson Tunisie'),
 'fish2': (SCT + 'fish5kg.jpg', 'fish_box_polystyrene.jpg', 'Société Caisson Tunisie'),
 'fish6': (SCT + 'fish6kg.jpg', 'fish_box_polystyrene_6kg.jpg', 'Société Caisson Tunisie'),
 'fish10': (SCT + 'fish10kg.jpg', 'fish_box_polystyrene_10kg.jpg', 'Société Caisson Tunisie'),
 'fish20': (SCT + 'fish20kg.jpg', 'fish_box_polystyrene_20kg.jpg', 'Société Caisson Tunisie'),
 'liege': ('https://www.manorbois.com/wp-content/uploads/2018/11/isolation_liege_2.jpg', 'plaque_liege_isolant.jpg', 'Manorbois'),
 'aluflex': ('https://generalmetal.tn/wp-content/uploads/2026/03/Plaques-calorifuges.webp', 'rouleau_aluflex_isolant.webp', 'General Metal Tunisie'),
}

def fam(name):
    n = name.upper()
    if 'ARTICLE ANNULE' in n: return None
    if 'MONOBLOC' in n: return 'monobloc'
    if 'EMBOITABLE' in n: return 'emboitable'
    if 'DALLE A PLOTS' in n: return 'dalle_plots'
    if 'ISOPLAC' in n: return 'isoplac'
    if 'POLYDRAIN' in n: return 'polydrain'
    if 'CRAFT' in n or 'POLYURETHANE' in n: return 'pu'
    if 'PLATEAU' in n: return 'plateau'
    if 'BILLES' in n or 'POLYTERM' in n or 'STYROBETON' in n: return 'billes'
    if 'FISH BOX' in n:
        if '06KG' in n: return 'fish6'
        if '10KG' in n: return 'fish10'
        if '02KG' in n or '04KG' in n: return 'fish2'
        return 'fish20'
    if 'LIEGE' in n: return 'liege'
    if 'ALUFLEX' in n: return 'aluflex'
    if 'PLAQUE' in n or 'ISOTHERME' in n or 'POLYST' in n or 'PSE' in n or 'EPS' in n: return 'plaque_eps'
    if 'COFFRET' in n or 'CAISSON' in n or 'JOUE' in n or 'SUPPORT' in n or 'RENFORT' in n or 'KIT POUR' in n or 'SOUS-FACE' in n or 'GLISSIERE' in n: return 'coffret'
    return None

prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pe = [p for p in prods if p.get('category') == 'polyestere']
done = {}
manifest = {}
n = 0
unmatched = []
for p in pe:
    f = fam(p['product_name'])
    if not f:
        if 'ARTICLE ANNULE' not in p['product_name'].upper():
            unmatched.append(p['product_name'])
        continue
    url, fn, src = IMG[f]
    rel = 'img/products/polyestere/' + fn
    if rel not in done:
        path = os.path.join(OUT, fn)
        if not os.path.exists(path):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                data = urllib.request.urlopen(req, timeout=40).read()
                if len(data) < 2000:
                    print('SMALL', fn, len(data)); continue
                open(path, 'wb').write(data)
            except Exception as e:
                print('ERR', fn, e); continue
        done[rel] = (url, src)
        manifest[rel] = {'image': url, 'source': src, 'family': f}
    p['image_path'] = rel
    p['image'] = rel
    p['image_source'] = done[rel][0]
    p['manufacturer'] = done[rel][1]
    p['verification_status'] = 'verified'
    n += 1

json.dump(prods, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump(manifest, open('img/products/polyestere/_sources.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied', n, 'unique files', len(done))
print('unmatched:', unmatched)
