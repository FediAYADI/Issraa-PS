# -*- coding: utf-8 -*-
import urllib.request, re, sys, time, json
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

def get(u):
    req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')

CATS = ['172','173','174','175','176','177','178','179','182','183','184','185','186','187','156','18','19']
out = {}
for cat in CATS:
    page = 0
    while page < 8:
        page += 1
        u = f'https://www.benzahra.tn/Produits/Catalogue?IdC={cat}&p={page}' if page > 1 else f'https://www.benzahra.tn/Produits/Catalogue?IdC={cat}'
        try:
            h = get(u)
        except Exception as e:
            print('ERR', u, e); break
        pairs = re.findall(r'<img alt="([^"]+)"[^>]*src="(/Images/Catalogue/\d+/\d+_moy\.jpg)"', h)
        # also reversed order variants
        if not pairs:
            pairs = re.findall(r'src="(/Images/Catalogue/\d+/\d+_moy\.jpg)"[^>]*alt="([^"]+)"', h)
            pairs = [(a, b) for b, a in pairs]
        new = 0
        for name, img in pairs:
            name = name.strip()
            if name and img not in out:
                out[img] = {'name': name, 'cat': cat}
                new += 1
        print(cat, 'p', page, 'pairs', len(pairs), 'new', new)
        if len(pairs) == 0 or new == 0:
            break
        time.sleep(0.8)
    time.sleep(1)

json.dump(out, open('benzahra_map.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('TOTAL', len(out))
