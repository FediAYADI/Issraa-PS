# -*- coding: utf-8 -*-
import urllib.request, re, sys, time, json
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

BASE = 'https://usa.sika.com'
def get(u):
    req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'replace')

h = open('sika_products.html', encoding='utf-8').read()
cats = sorted(set(re.findall(r'href="(/en/construction/[^"]+\.html)"', h)))
cats = [c for c in cats if 'solutions' not in c and c.count('/') <= 4]
print('categories:', len(cats))

prods = {}  # url -> name
for c in cats:
    try:
        ch = get(BASE + c)
        # product links look like /en/products/<slug>.html
        links = sorted(set(re.findall(r'href="(/en/products/[^"]+\.html)"', ch)))
        # try to capture product names near links
        for l in links:
            prods.setdefault(l, '')
        print(c, len(links))
    except Exception as e:
        print('ERR', c, str(e)[:100])
    time.sleep(0.6)

print('total product urls:', len(prods))
json.dump(sorted(prods), open('sika_prod_urls.json', 'w'), indent=1)
