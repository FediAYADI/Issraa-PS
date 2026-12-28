# -*- coding: utf-8 -*-
import json, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

fams = json.load(open('sika_families.json', encoding='utf-8'))

# hand-curated slug stems per family -> list of candidate slugs (tried in order)
CAND = {
 'SIKA 4A': ['sika-4a'],
 'SILICONE MAXIMUM 1000': ['maximum-1000', 'silicone-maximum-1000'],
 'SIKA ACTIVATOR': ['sika-activator', 'sika-aktivator'],
 'SIKA ANCHORFIX': ['sika-anchorfix-1', 'sika-anchorfix-2', 'sika-anchorfix-3', 'sika-anchorfix'],
 'SIKA ANTISOL': ['sika-antisol-e-40', 'sika-antisol'],
 'SIKA WATERBAR': ['sika-waterbar', 'sika-waterbar-v-32'],
 'SIKABITUSEAL': ['sikabituseal-t-140-pg', 'sikabituseal', 'sika-bituseal'],
 'SIKA BOOM': ['sika-boom-fr', 'sika-boom', 'sika-boom-p', 'sika-boom-s'],
 'SIKA BV': ['sika-bv-40', 'sika-bv'],
 'SIKA CARBODUR': ['sika-carbodur', 'sikadur-combiflex'],
 'SIKA CERAM': ['sika-ceram-100', 'sika-ceram-105', 'sika-ceram-106', 'sika-ceram-205', 'sika-ceram-206', 'sika-ceram', 'sikaceram-105-multi'],
 'SIKA CHAPDUR': ['sika-chapdur-premix', 'sika-chapdur'],
 'SIKA CLEANER': ['sika-cleaner-205', 'sika-cleaner'],
 'SIKA DECAPEUR': ['sika-decapeur-lisseur', 'sika-decap-t', 'sika-decapeur'],
 'SIKA DECOR': ['sika-decor-801', 'sika-decor-803', 'sika-decor'],
 'SIKA FASTFIX': ['sika-fastfix-138-tp', 'sika-fastfix'],
 'SIKA FIBERNET': ['sika-fibernet-120-fc', 'sika-fibernet'],
 'SIKA FIRESTOP': ['sika-firestop-profile-hd', 'sika-firestop-mastic'],
 'SIKA GROUT': ['sika-grout-212', 'sika-grout-213', 'sika-grout-234', 'sika-grout'],
 'SIKA IGOLFLEX': ['sika-igolflex-183', 'sika-igolflex'],
 'SIKA IMPER': ['sika-imper-mur', 'sika-imper'],
 'SIKA JOINT': ['sika-joint-silicone', 'sika-joint'],
 'SIKA LEVEL': ['sika-level-110', 'sika-level'],
 'SIKA LITE': ['super-sikalite', 'sika-lite'],
 'SIKA MAXTACK': ['sika-maxtack', 'sika-tack-go'],
 'SIKA MONOTOP': ['sika-monotop-1010', 'sika-monotop-412', 'sika-monotop-610', 'sika-monotop-612', 'sika-monotop-650', 'sika-monotop-910', 'sika-monotop-100', 'sika-monotop-108', 'sika-monotop-112', 'sika-monotop'],
 'SIKA MULTI': ['sika-multiseal', 'sika-multiprimer-marine'],
 'SIKA POWER FIX': ['sika-power-fix'],
 'SIKA PRIMER': ['sika-primer-11w', 'sika-primer-21w', 'sika-primer-206', 'sika-primer-207', 'sika-primer-210', 'sika-primer-290', 'sika-primer'],
 'SIKA SCREED': ['sika-screed-1', 'sika-screed'],
 'SIKA SEPAROL': ['sika-separol-w-220', 'sika-separol'],
 'SIKA TEMPO': ['sika-tempo-12', 'sikaviscrete-tempo-12'],
 'SIKA VISCOCRETE': ['sikaviscrete-krono-20he', 'sikaviscrete-krono-46', 'sika-viscocrete', 'sikaviscrete'],
 'SIKA VISCOREP': ['sika-viscorep'],
 'SIKA WATERBAR': ['sika-waterbar-v-32', 'sika-waterbar', 'sika-banden-m-35', 'sika-banden-v-20'],
 'SIKA WRAP': ['sika-wrap-230-c', 'sika-wrap'],
 'SIKA WT': ['sika-wt-200-p', 'sika-wt'],
 'SIKACERAM 510': ['sikaceram-510-joint', 'sikaceram-510'],
 'SIKACERAM CLEAN GROUT': ['sikaceram-clean-grout', 'sikaceram-clean'],
 'SIKACERAM EPOXYGROUT': ['sikaceram-epoxygout', 'sikaceram-epoxygrout'],
 'SIKACIM': ['sikacim-fibre-6mm', 'sikacim'],
 'SIKACRETE': ['sikacrete-hd', 'sikacrete-n', 'sikacrete-ucs', 'sikacrete'],
 'SIKACRYL': ['sikacryl-150', 'sikacryl-hm', 'sikacryl'],
 'SIKADHER': ['sika-deher', 'sikadher'],
 'SIKADUR': ['sikadur-30-colle', 'sikadur-32-lp', 'sikadur-42', 'sikadur-43', 'sikadur-52', 'sikadur-54', 'sikadur-330', 'sikadur-impregnation-900', 'sikadur-injection-lp', 'sikadur-combiflex-sg-10', 'sikadur'],
 'SIKAFIBRE': ['sikafibre-metal', 'sikafibre-vegetal', 'sikafibres-anti-fissures-12mm', 'sikafibre'],
 'SIKAFILL': ['sikafill-100', 'sikafill-200-fibres', 'sikafill-80', 'sikafill'],
 'SIKAFLEX': ['sikaflex-221', 'sikaflex-252', 'sikaflex-255', 'sikaflex-290', 'sikaflex-291', 'sikaflex-292', 'sikaflex-295', 'sikaflex-298', 'sikaflex-521', 'sikaflex-112', 'sikaflex-118', 'sikaflex-222', 'sikaflex-pro-11fc', 'sikaflex-pro-3', 'sikaflex-pro-20fc', 'sikaflex-solo', 'sikaflex-tank', 'sikaflex'],
 'SIKAFLOOR': ['sikafloor-110', 'sikafloor-156', 'sikafloor-161', 'sikafloor-2540', 'sikafloor-263', 'sikafloor-264', 'sikafloor-381', 'sikafloor-400', 'sikafloor'],
 'SIKAGARD': ['sikagard-62', 'sikagard-104', 'sikagard-145', 'sikagard-199', 'sikagard-240', 'sikagard-681', 'sikagard-poolcoat', 'sikagard'],
 'SIKA GROUT': ['sika-grout-212', 'sika-grout-213', 'sika-grout-234', 'sika-grout'],
 'SIKA GROUTE': ['sika-grout-212', 'sika-grout-213', 'sika-grout-234', 'sika-grout'],
 'SIKALASTIC': ['sikalastic-200-w', 'sikalastic-220-w', 'sikalastic-260', 'sikalastic-560', 'sikalastic-m-640', 'sikalastic-670', 'sikalastic-1-k', 'sikalastic-1-c', 'sikalastic-etancheite', 'sikalastic-finition', 'sikalastic'],
 'SIKALATEX': ['sikalatex', 'sika-latex'],
 'SIKAMENT': ['sikament-90', 'sikament-mf-90', 'sikament'],
 'SIKAMUR': ['sikamur-dry', 'sikamur-finish', 'sikamur-injectocream', 'sikamur'],
 'SIKAREP': ['sikarep-05', 'sikarep-817', 'sikarep'],
 'SIKASEAL': ['sikaseal-108', 'sikaseal-tapes-f', 'sikaseal'],
 'SIKASHIELD': ['sikashield-p-34', 'sikashield'],
 'SIKASIL': ['sikasil-ac', 'sikasil-multiplus', 'sikasil-pool', 'sikasil'],
 'SIKASWELL': ['sikaswell-a-2005', 'sikaswell-a-2010', 'sikaswell-s2', 'sikaswell'],
 'SIKATACK': ['sika-tack-drive', 'sika-tack-go', 'sikatack'],
 'SIKATOP': ['sikatop-107', 'sikatop-121', 'sikatop-122', 'sikatop-141', 'sikatop-145', 'sikatop-209', 'sikatop'],
 'SIKAWALL': ['sikawall-570-monowall', 'sikawall-570', 'sikawall'],
}
# fix family keys that have different names in fams json
KEYMAP = {}
for k in fams:
    KEYMAP[k] = k
# families not in CAND get probed via slugified name
import unicodedata
def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-').lower()
    return s

cands = {}
for fam in fams:
    keys = CAND.get(fam, [])
    if not keys:
        # derive from family name: strip '??? ' prefix
        base = fam.replace('??? ', '')
        keys = [slugify(base)]
    cands[fam] = keys
print(len(cands), 'families')

HOSTS = ['https://usa.sika.com/en/products/{}.html', 'https://www.sika.com/en/products/{}.html']

def probe(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=25)
        if r.status != 200:
            return None, None
        h = r.read().decode('utf-8', 'replace')
        # find product image
        img = None
        m = re.search(r'property="og:image"\s+content="([^"]+)"', h)
        if m: img = m.group(1)
        if not img:
            m = re.search(r'(https://(?:dynamicmedia|pim2)\.sika\.com/[^"\'\s)]+\.(?:jpg|jpeg|png|webp))', h)
            if m: img = m.group(1)
        if not img:
            m = re.search(r'(https://[^"\'\s)]+\.(?:jpg|jpeg|png|webp))', h)
            if m and 'sika' in m.group(1): img = m.group(1)
        return img, h
    except Exception:
        return None, None

results = {}
for fam, keys in cands.items():
    found = None
    for k in keys:
        for host in HOSTS:
            url = host.format(k)
            img, h = probe(url)
            if img:
                found = {'fam': fam, 'slug': k, 'page': url, 'img': img}
                break
            # also accept page 200 without image -> mark but keep trying
        if found:
            break
    results[fam] = found
    print(('HIT ' if found else 'MISS ') + fam + (' -> ' + found['img'][:90] if found else ''))
    time.sleep(0.4)

json.dump(results, open('sika_probe.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('hits:', sum(1 for v in results.values() if v), '/', len(results))
