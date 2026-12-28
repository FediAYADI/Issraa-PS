# -*- coding: utf-8 -*-
import urllib.request, re, os, sys, json
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = 'img/products/piscine'
os.makedirs(OUT, exist_ok=True)

# product_name -> poolstar.tn url
PAGES = {
    'ANTI-ALGUES ALGOTREAT - POOLSTAR 05L': 'https://www.poolstar.tn/shop/algotreat-5-anti-algues-poolstar-algotreat-5l-7210',
    'BROSSE DE PAROIE COURBEE - 45CM': 'https://www.poolstar.tn/shop/p1401cb-brosse-de-paroi-standard-45cm-courbee-7482',
    'CHLORE CHOC STABILISE GRANULE - POOLSTAR': 'https://www.poolstar.tn/shop/duline-pro-1-chlore-stabilise-choc-en-granules-poolstar-duline-pro-1kg-7376',
    'CHLORE CHOC STABILISE GRANULE - POOLSTAR 5KG': 'https://www.poolstar.tn/shop/duline-pro-5-chlore-stabilise-choc-en-granules-poolstar-duline-pro-5kg-7375',
    'CHLORE CHOC STABILISE GRANULE - DULINE PRO 5KG': 'https://www.poolstar.tn/shop/duline-pro-5-chlore-stabilise-choc-en-granules-poolstar-duline-pro-5kg-7375',
    'CHLORE MULTIFONCTION EN GALET - POOLSTAR 5KG': 'https://www.poolstar.tn/shop/muline-5-chlore-multifonctions-en-galets-de-200gr-poolstar-muline-5kg-7471',
    'EPUISETTE DE SURFACE - SHARK SERIES': 'https://www.poolstar.tn/shop/36613-epuisette-de-surface-shark-series-7116',
    'EPUISETTE DE SURFACE - BLEUE': 'https://www.poolstar.tn/shop/p1302bu-epuisette-de-surface-bleue-p1302bu-7481',
    'EPUISETTE DE FOND - SHARK SERIES': 'https://www.poolstar.tn/shop/p1202bu-epuisette-de-fond-en-plastique-7479',
    'FLOCULANT LIQUIDE NET PRO - POOLSTAR 5L': 'https://www.poolstar.tn/shop/netpro-5-floculant-liquide-poolstar-net-pro-5l-7474',
    'MANCHE TELESCOPIQUE EN ALU. 0.8MM 2*2.40M': 'https://www.poolstar.tn/shop/p1733bu-s-manche-telescopique-en-aluminium-0-8mm2x240cm-7487',
    'MANCHE TELESCOPIQUE EN ALU. -  2*2.50M': 'https://www.poolstar.tn/shop/ats-hte022-manche-telescopique-2-2-5-7269',
    'REGULATEUR PH- - POOLSTAR / KG': 'https://www.poolstar.tn/shop/ph-1-reducteur-de-ph-en-poudre-poolstar-ph-1kg-7499',
    'REDUCTEUR PH- EN POUDRE - POOLSTAR 5KG': 'https://www.poolstar.tn/shop/ph-5kg-reducteur-de-ph-en-poudre-poolstar-ph-5kg-7500',
    'TEST EN KIT BASIC PH & CL - 20CC': 'https://www.poolstar.tn/shop/p1920bl-test-en-kit-basic-ph-cl-20cc-7490',
    'TETE DE BALAIS TRIANGULAIRE': 'https://www.poolstar.tn/shop/p1003bu-tete-de-balai-triangulaire-7476',
    'TETE DE BALAIS XL FLEXIBLE': 'https://www.poolstar.tn/shop/p1008bu-tete-de-balai-xl-flexible-7477',
}

def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read()

man = {}
for name, url in PAGES.items():
    try:
        h = get(url).decode('utf-8', 'replace')
        m = re.search(r'property="og:image" content="([^"]+)"', h)
        img = m.group(1) if m else None
        if not img:
            print('NOIMG', name); continue
        ext = '.jpg'
        mm = re.search(r'\.(png|webp|jpe?g)', img, re.I)
        data = get(img)
        fn = re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_')[:80] + ext
        path = os.path.join(OUT, fn)
        open(path, 'wb').write(data)
        man[name] = {'page': url, 'image': img, 'file': 'img/products/piscine/' + fn, 'bytes': len(data)}
        print('OK', fn, len(data), '<-', name)
    except Exception as e:
        print('ERR', name, e)

json.dump(man, open(os.path.join(OUT, '_ps_sources.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('done', len(man))
