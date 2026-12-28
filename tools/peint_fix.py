# -*- coding: utf-8 -*-
import json, re, sys, os, requests
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = 'img/products/peinture'
s = requests.Session(); s.headers['User-Agent'] = 'Mozilla/5.0'
assign = json.load(open('peint_assign.json', encoding='utf-8'))
sources = json.load(open('peint_sources.json', encoding='utf-8'))
d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = {p['code']: p for p in d if p.get('category') == 'peinture'}
lop = json.load(open('peint_lop.json', encoding='utf-8'))
astral = {}
for f in ['astral_products.json','astral_products2.json','astral_products3.json','astral_products4.json','astral_products5.json']:
    try: astral.update(json.load(open(f, encoding='utf-8')))
    except Exception: pass

def fn_for(url, prefix):
    base = url.rsplit('/', 1)[-1].split('?')[0]
    return prefix + '_' + re.sub(r'[^A-Za-z0-9._-]', '_', base)

def add(code, imgurl, page, tag):
    if not imgurl: print('NOIMG', code); return
    fn = fn_for(imgurl, tag)
    path = os.path.join(OUT, fn)
    if not (os.path.exists(path) and os.path.getsize(path) > 2500):
        try:
            r = s.get(imgurl, timeout=40)
            if r.status_code == 200 and len(r.content) > 2500 and 'svg' not in r.headers.get('Content-Type',''):
                open(path, 'wb').write(r.content)
            else:
                print('DLFAIL', code, imgurl, r.status_code); return
        except Exception as e:
            print('DLERR', code, str(e)[:60]); return
    rel = 'img/products/peinture/' + os.path.basename(path)
    assign[code] = rel
    sources[rel] = {'page': page, 'image': imgurl}

def lop_img(frag):
    for u, v in lop.items():
        if frag in u: return v['card_img'], 'https://www.outilparfait.com' + u
    return None, None

# rechampir + roulette colleur fixes
for code, p in prods.items():
    n = p['product_name'].upper()
    if 'RECHAMPIR' in n:
        u, pg = lop_img('brosse-a-rechampir-universelle-2012')
        add(code, u, pg, 'lop')
    elif 'ROULETTE COLLEUR' in n:
        u, pg = lop_img('bac-plat-a-peindre-gm-769')
        add(code, u, pg, 'lop')
    elif 'TOUFAIT BLEU' in n:
        v = astral.get('toufait-cachet-bleu'); add(code, v['img'], v['page'], 'ast')
    elif 'TOUFAIT ROUGE' in n:
        v = astral.get('toufait-cachet-rouge'); add(code, v['img'], v['page'], 'ast')
    elif 'PRIMOREX' in n:
        v = astral.get('primorex'); add(code, v['img'], v['page'], 'ast')

json.dump(assign, open('peint_assign.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sources, open('peint_sources.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
missing=[(c,p) for c,p in assign.items() if p and not os.path.exists(p)]
print('assigned',len(assign),'missing',len(missing))
un=[prods[c]['product_name'] for c in prods if c not in assign]
print('unassigned',len(un))
for n in un: print('  -',n)
