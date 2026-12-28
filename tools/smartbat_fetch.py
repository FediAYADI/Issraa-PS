# -*- coding: utf-8 -*-
import urllib.request, ssl, re, json, time, os

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
UA = {'User-Agent': 'Mozilla/5.0'}

slugs = ['smarteco-gris','mortier-colles-marteco-s50-sac-25g-blanc',
'enduit-de-garnissage-ecopret-cachet-rouge-sac-25kg','enduit-de-garnissage-ecopret-cachet-rouge-seau-3kg',
'enduit-de-lissage-ecopret-cachet-bleu-sac-25kg','enduit-de-lissage-ecopret-cachet-bleu-seau-3kg',
'ciment-colle-smartcol-s200-sac-25kg','mortier-monocomposant-smartetanche-20kg','mortier-monocomposant-smartetanche-3kg',
'enduit-a-joint-smartfiller-4h-sac-25kg','enduit-a-jointsmartfiller-8h-sac-25kg',
'enduit-a-joint-aquafiller-8h-sac-25kg','enduit-a-joint-aquafiller-8h-seau',
'ciment-colle-smartflex-s-300-sac-25kg','ciment-colle-smartfix-s-100-sac-25kg',
'enduit-de-lissage-smartopret-sp2-sac-20kg','enduit-de-lissage-smartopret-sp2-seau-3kg',
'enduit-de-garnissage-smartopret-sp1-sac-20kg','enduit-de-garnissage-smartopret-sp1-seau-3kg',
'enduit-monocouche-s-pro-sac-25kg','enduit-de-reparation-smartrep-sac-20kg',
'enduit-de-reparation-smartrep-seau-3kg','smartpate-1-seau-5kg','seau-smartpate1-20kg',
'enduit-decoratif-tyrolien-blanc-sac-25g','enduit-decoratif-tyrolien-gris-sac-25g','enduit-decoratif-tyrolien-beige-sac-25g']

SKIP = ('flags/','fbrfg/','elementor','cropped-','favicon','site.webmanifest','browserconfig',
        'logo','certificat','fiche-technique','.css','.js','final-1024','rev-')

def fetch(u, tries=3):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90, context=ctx).read().decode('utf-8','replace')
        except Exception as e:
            if i == tries-1: return None
            time.sleep(4)

out = {}
for s in slugs:
    h = fetch(f'http://web.archive.org/web/2026/https://smartbat.tn/{s}/')
    if not h:
        print('ERR', s); continue
    # all uploads image urls
    cands = []
    for m in re.finditer(r'wp-content/uploads/([^"\'<>\s\\]+?\.(?:png|jpg|jpeg|webp))', h):
        u = 'https://smartbat.tn/wp-content/uploads/' + m.group(1)
        if any(k in u.lower() for k in SKIP): continue
        if re.search(r'-\d{2,4}x\d{2,4}\.', u): continue  # sized variant
        if u not in cands: cands.append(u)
    t = re.search(r'<title>(.*?)</title>', h, re.S)
    t = re.sub(r'\s+',' ',t.group(1)).strip() if t else ''
    out[s] = {'title': t, 'cands': cands, 'page': f'https://smartbat.tn/{s}/'}
    print(s, '|', t[:50], '|', len(cands), 'cands')
    for c in cands[:6]: print('    ', c.split('/')[-1])
    time.sleep(0.5)

json.dump(out, open('smartbat_pages.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('DONE')
