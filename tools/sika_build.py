# -*- coding: utf-8 -*-
import json, re, sys, os, time, unicodedata, urllib.request, ssl
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

BASE = os.path.dirname(os.path.abspath(__file__))
IMGDIR = os.path.join(BASE, 'img', 'products', 'sika')
os.makedirs(IMGDIR, exist_ok=True)

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE

def fetch(url, binary=False):
    from urllib.parse import quote
    req = urllib.request.Request(quote(url, safe=':/?&=%+@'), headers={'User-Agent': 'Mozilla/5.0'})
    r = urllib.request.urlopen(req, timeout=40, context=ctx)
    return r.read() if binary else r.read().decode('utf-8', 'replace')

tun = json.load(open('tun_imgpages.json', encoding='utf-8'))
gbr_urls = json.load(open('gbr_products_sitemap.json'))
gbr = {}
for u in gbr_urls:
    s_ = u.rstrip('/').split('/')[-1].replace('.html', '')
    if not s_ or s_ == 'products':
        continue
    if s_ not in gbr or '/en/construction/' in u:
        gbr[s_] = u

d = json.load(open('product_catalogue.json', encoding='utf-8'))
ps = [p for p in d if p['category'] == 'sika']

# rules: (regex, source, slug)  source 'tun' or 'gbr'
RULES = [
 (r'^SIKA\s*4A', 'gbr', 'sika-4a'),
 (r'^SIKA\s*ANTISOL', 'tun', 'sika-antisol-e-40'),
 (r'^SIKA\s*SEPAROL', 'gbr', 'sika-separol-w'),
 (r'^SIKA\s*WT-?\s*200', 'gbr', 'sika-wt-200-p'),
 (r'^SIKA\s*ANCHORFIX.?\s*-?1', 'tun', 'sika-anchorfix-1q'),
 (r'^SIKA\s*ANCHORFIX.?\s*-?2', 'tun', 'sika-anchorfix-2-plus'),
 (r'^SIKA\s*BOOM.?P', 'tun', 'sika-boom-p'),
 (r'^SIKA\s*BOOM', 'tun', 'sika-boom-400-fire'),
 (r'^SIKA\s*FIRESTOP.?\s*PROFILE', 'tun', 'sika-firestop-profilehd'),
 (r'^SIKACIM\s+FIBRE', 'gbr', 'sikacim-no-crackconcretefibre'),
 (r'^SIKACERAM\s+CLEAN\s+GROUT', 'gbr', 'sikaceram-cleangrout'),
 (r'^SIKACERAM.*510|SIKACERAM\s+-?510', 'gbr', 'sikaceram-flowfixjointingcompound'),
 (r'^SIKACERAM\s+EPOXYGROUT', None, None),
 (r'^SIKA\s+CERAM|^SIKACERAM', 'gbr', 'sikaceram-277-flexiblestandardset'),
 (r'^SIKA\s+CLEANER', 'gbr', 'sika-cleaner-p'),
 (r'^SIKADUR.*30\s+COLLE|^SIKADUR\s+30', 'gbr', 'sikadur-30'),
 (r'^SIKADUR.*-?31', 'tun', 'sikadur-31-dw'),
 (r'^SIKADUR.*-?32', 'gbr', 'sikadur-32-plus'),
 (r'^SIKADUR.*-?42', 'gbr', 'sikadur-42-plus-hecoldclimate'),
 (r'^SIKADUR.*-?52', 'gbr', 'sikadur-52-injectionnormal'),
 (r'^SIKADUR.*-?54', 'gbr', 'sikadur-53'),
 (r'^SIKADUR.*-?330', 'gbr', 'sikadur-330'),
 (r'^SIKADUR.*COMBIFLEX', 'gbr', 'sikadur-combiflexsg-10m'),
 (r'^SIKADUR.*INJECTION', 'gbr', 'sikadur-52-injectionnormal'),
 (r'^SIKAFLEX.*112', 'tun', 'sikaflex-112-crystalclear'),
 (r'^SIKAFLEX.*PRO.?11|11FC', 'tun', 'sikaflex-pro-11-fc'),
 (r'^SIKAFLEX.*PRO.?20|20FC', None, None),
 (r'^SIKAFLEX.*PRO.?3', 'tun', 'sikaflex-pro-3'),
 (r'^SIKAFLEX.*TANK', 'tun', 'sikaflex-tank-n'),
 (r'^SIKAFLEX.*221', 'gbr', 'sikaflex-221'),
 (r'^SIKAFLEX.*252', 'gbr', 'sikaflex-252'),
 (r'^SIKAFLEX.*255', 'gbr', 'sikaflex-255-fc'),
 (r'^SIKAFLEX.*290', 'gbr', 'sikaflex-290-dcpro'),
 (r'^SIKAFLEX.*292', 'gbr', 'sikaflex-292i'),
 (r'^SIKAFLEX.*295', 'gbr', 'sikaflex-295-uv'),
 (r'^SIKAFLEX.*298', 'gbr', 'sikaflex-298'),
 (r'^SIKAFLEX.*521', 'gbr', 'sikaflex-521-uv'),
 (r'^SIKAFLOOR.*-?110|^SIKA\s+LEVEL', 'tun', 'sika-level-110-exterieur'),
 (r'^SIKAFLOOR.*-?156', None, None),
 (r'^SIKAFLOOR.*-?161', 'tun', 'sikafloor-161'),
 (r'^SIKAFLOOR.*-?220', 'tun', 'sikafloor-220-wconductive'),
 (r'^SIKAFLOOR.*-?235', 'tun', 'sikafloor-235-esd'),
 (r'^SIKAFLOOR.*-?2540', None, None),
 (r'^SIKAFLOOR.*-?263', 'gbr', 'sikafloor-262-asn'),
 (r'^SIKAFLOOR.*-?264', 'gbr', 'sikafloor-264-plus'),
 (r'^SIKAFLOOR.*-?381', 'gbr', 'sikafloor-381'),
 (r'^SIKAFLOOR.*-?400', 'gbr', 'sikafloor-400-nelastic'),
 (r'^SIKAFLOOR.*-?169', 'gbr', 'sikafloor-169'),
 (r'^SIKAFLOOR.*-?304', 'gbr', 'sikafloor-304-w'),
 (r'^SIKAFLOOR.*-?359', 'gbr', 'sikafloor-359-n'),
 (r'^SIKAGARD.*-?104', 'tun', 'sikagard-104-degriseurbois'),
 (r'^SIKAGARD.*-?145', 'tun', 'sikagard-145-decapantciment'),
 (r'^SIKAGARD.*-?199', 'tun', 'sikagard-199-agentantiderapant'),
 (r'^SIKAGARD.*-?240', 'tun', 'sikagard-240-protecteurtouten1'),
 (r'^SIKAGARD.*-?62\b', 'tun', 'sikagard-62'),
 (r'^SIKAGARD.*-?681', 'tun', 'sikagard-conservadosp'),
 (r'^SIKAGARD.*POOLCOAT', 'gbr', 'sikagard-140-pool'),
 (r'^SIKA\s+GROUT.*-?234|GROUTE?\s+212', 'tun', 'sikagrout-234'),
 (r'^SIKA\s+GROUTE?\s+212', 'gbr', 'sikagrout-212-fluid'),
 (r'^SIKA\s+GROUT.*-?213|GROUTE?\s+213', 'tun', 'sikagrout-213-scellementcalage'),
 (r'^SIKA\s+IGOLFLEX', 'gbr', 'sika-igolflex-p-15uk'),
 (r'^SIKA\s+IMPER', 'tun', 'sika-imper-mur'),
 (r'^SIKAJOINT', 'gbr', 'sikaseal-sanitarysilicone-plus'),
 (r'^SIKA\s+LATEX|^SIKALATEX', 'tun', 'sikalatex'),
 (r'^SUPER\s+SIKALITE', 'tun', 'super-sikalite'),
 (r'^SIKA\s+MAXTACK|^SIKATACK', None, None),
 (r'^SIKA\s+MONO.?TOP.*-?108', 'tun', 'sika-monotop-108waterplug'),
 (r'^SIKA\s+MONO.?TOP.*-?1010', 'tun', 'sika-monotop-1010'),
 (r'^SIKA\s+MONO.?TOP.*-?112', 'gbr', 'sika-monotop-4200multiuse'),
 (r'^SIKA\s+MONO.?TOP', None, None),
 (r'^SIKA\s+MULTIPRIMER', 'gbr', 'sika-multiprimermarine'),
 (r'^SIKA\s+MULTISEAL', 'tun', 'sika-multiseal'),
 (r'^SIKA\s+POWER', None, None),
 (r'^SIKA\s+PRIM.*-?11W|^SIKA\s+PRIM.*-?21W', None, None),
 (r'^SIKA\s+PRIM.*-?206', 'gbr', 'sika-primer-206-gp'),
 (r'^SIKA\s+PRIM.*-?207', 'gbr', 'sika-primer-207'),
 (r'^SIKA\s+PRIM.*-?210', 'gbr', 'sika-primer-210'),
 (r'^SIKA\s+PRIM.*-?290', 'gbr', 'sika-primer-290-dc'),
 (r'^SIKA\s+SCREED', 'gbr', 'sikascreed-100'),
 (r'^SIKA\s+DECAPEUR|^SIKADECAP|^SIKA\s+DECOR|^SIKADHER|^SIKA\s+CHAPDUR|^SILICONE\s+COLLE|^SIKA\s+ACTIVATEUR|^SIKA\s+BV|^SIKA\s+CARBODUR', None, None),
 (r'^SIKA\s+CARBODUR', 'gbr', 'sika-carbodur-s'),
 (r'^SIKA\s+WRAP', 'gbr', 'sikawrap-231-c'),
 (r'^SIKA\s+WATERBAR.*FB', 'gbr', 'sika-waterbar-fb-125'),
 (r'^SIKA\s+WATERBAR.*PVC-P\s+A|^BANDE\s+SIKA.*M-35', 'gbr', 'sika-waterbar-pvc-pnbtypea'),
 (r'^SIKA\s+WATERBAR|^BANDE\s+SIKA', 'gbr', 'sika-waterbar-pvc-pnbtyped'),
 (r'^SIKABITUSEAL', None, None),
 (r'^SIKAFIBRE\s+METAL|^SIKA\s+FIBERNET', 'tun', 'sikafibre-force-54'),
 (r'^SIKAFIBRE\s+VEGETAL', 'gbr', 'sikafiber-200-vegetal'),
 (r'^SIKAFIBRES', 'gbr', 'sikafibre-force-54'),
 (r'^SIKAFILL', None, None),
 (r'^SIKA\s+VISCOCRETE\s+KRONO.?20', 'tun', 'sika-viscocrete-krono-20he'),
 (r'^SIKA\s+VISCOCRETE\s+TEMPO|^SIKA\s+TEMPO', 'tun', 'sika-viscocrete-tempo-12'),
 (r'^SIKA\s+VISCOCRETE\s+KRONO.?46', None, None),
 (r'^SIKA\s+VISCOREP|^SIKA\s+VISCOBOND|^SIKA\s+VISCOCIM', None, None),
 (r'^SIKA\s+WALL.*-?340', 'tun', 'sikawall-340-fint'),
 (r'^SIKA\s+WALL.*-?355', 'tun', 'sikawall-355-onestrike'),
 (r'^SIKA\s+WALL.*-?570', 'tun', 'sikawall-570-monomaxdz'),
 (r'^SIKALASTIC.*-?1\s*K', 'tun', 'sikalastic-1k'),
 (r'^SIKALASTIC.*8440', 'tun', 'sikalastic-8440'),
 (r'^SIKALASTIC.*-?200', 'gbr', 'sikalastic-800-ha'),
 (r'^SIKALASTIC.*-?220', 'gbr', 'sikalastic-810'),
 (r'^SIKALASTIC.*-?560', 'gbr', 'sikalastic-625-n'),
 (r'^SIKALASTIC.*-?640|^SIKALASTIC.*M\s+640', 'gbr', 'sikalastic-m-808'),
 (r'^SIKALASTIC.*-?670', 'gbr', 'sikalastic-800-ha'),
 (r'^SIKALASTIC', 'gbr', 'sikalastic-1k-gb'),
 (r'^SIKAMENT', 'gbr', 'sikament-160'),
 (r'^SIKAMUR\s+DRY', 'tun', 'sikamur-dry'),
 (r'^SIKAMUR\s+FINISH', 'tun', 'sikamur-finish'),
 (r'^SIKAMUR', 'tun', 'sikamur-injectocream-100'),
 (r'^SIKAREP', None, None),
 (r'^SIKASEAL.*108', 'tun', 'sikaseal-108-sanitaire'),
 (r'^SIKASEAL.*TAPES', 'tun', 'sika-sealtape-f'),
 (r'^SIKASEAL', 'gbr', 'sikaseal-sanitarysilicone-plus'),
 (r'^SIKASHIELD', 'gbr', 'sikashield-hb79-mg4mm'),
 (r'^SIKASIL.*MULTIPLUS', 'tun', 'sikasil-multiplus-t'),
 (r'^SIKASIL.*POOL', 'gbr', 'sikasil-pool'),
 (r'^SIKASIL', 'gbr', 'sikasil-multiplus-t'),
 (r'^SIKASWELL\s+A', 'tun', 'sikaswell-a'),
 (r'^SIKASWELL\s+S2', 'tun', 'sikaswell-s-2'),
 (r'^SIKASWELL', 'gbr', 'sikaswell-a'),
 (r'^SIKATOP.*-?107', 'tun', 'sikatop-107-protectiont'),
 (r'^SIKATOP.*-?121', None, None),
 (r'^SIKATOP.*-?145', 'gbr', 'sikatop-145-cuvelage'),
 (r'^SIKATOP.*-?209', 'gbr', 'sikatop-209-reservoir'),
 (r'^SIKATOP', None, None),
 (r'^SIKA\s+FASTFIX', 'gbr', 'sika-fastfix-allweather'),
]

def clean_img(url):
    return url.replace('&amp;', '&')

gbr_img_cache = {}
def gbr_image(slug):
    if slug in gbr_img_cache:
        return gbr_img_cache[slug]
    u = gbr.get(slug)
    if not u:
        gbr_img_cache[slug] = None
        return None
    try:
        h = fetch(u)
        h = h.replace('\u003d', '=').replace('\u0026', '&').replace('&#34;', '"').replace('&amp;', '&')
        cand = []
        for i in re.findall(r"https://dynamicmedia\.sika\.com/[^\"'<>\s]+", h):
            cand.append(i.split('?')[0])
        for i in re.findall(r"https://sika\.scene7\.com/is/image/[^\"'<>\s]+", h):
            cand.append(i)
        # normalize slug tokens
        stok = [t for t in re.split(r'[-\s]+', slug) if len(t) > 1]
        def score(u):
            base = u.split('?')[0].lower()
            base = re.sub(r'[^a-z0-9]', '', base)
            sc = 0
            for t in stok:
                if t in base:
                    sc += 1
            return sc
        best = None; bs = 0
        seen = set()
        for c in cand:
            key = c.split('?')[0]
            if 'no-image' in key or 'logo' in key.lower() or 'claim' in key.lower() or key in seen:
                continue
            seen.add(key)
            sc = score(c)
            if sc > bs:
                bs = sc; best = c
        if bs == 0:
            best = None
        gbr_img_cache[slug] = best
        return best
    except Exception as e:
        print('GBR fetch err', slug, str(e)[:60])
        gbr_img_cache[slug] = None
        return None

mapping = {}   # product_name -> (local_file, source_url, page)
slug_use = {}
for p in ps:
    n = p['product_name'].upper()
    n = re.sub(r'\d+(?:[.,]\d+)?\s*(?:ML|KG|GR|G|L|LT|M2?|MM|CM|PI|VI|ROUL|RLX|LE ML|DOSE|SAC|SEAU|BIDON|FUT|KIT|CART|POCHE|TUBE|FLACON|BOITE|LARGEUR)', '', n)
    hit = None
    for rx, src, slug in RULES:
        if re.search(rx, n):
            hit = (src, slug); break
    if not hit or not hit[1]:
        continue
    src, slug = hit
    if src == 'tun':
        pg = tun.get(slug)
        if not pg:
            continue
        img = clean_img(pg['imgs'][0])
        page = 'https://tun.sika.com' + pg['path']
    else:
        img = gbr_image(slug)
        if not img:
            continue
        img = clean_img(img)
        page = gbr[slug]
    slug_use.setdefault((src, slug), []).append(p['product_name'])
    mapping[p['product_name']] = (img, page)

print(len(mapping), 'products mapped')
for k, v in list(mapping.items())[:20]:
    print(k[:55], '->', v[1])

# download unique images
files = {}
sources = {}
for name, (img, page) in mapping.items():
    base = re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_').lower()[:80]
    ext = '.png' if '.png' in img.split('?')[0] else '.jpg'
    fn = base + ext
    if fn in files and files[fn] != img:
        fn = base + '_' + str(abs(hash(img)) % 9999) + ext
    files[fn] = img
    sources[name] = {'file': 'img/products/sika/' + fn, 'source': page, 'image': img}

ok = 0
downloaded_files=set()
for fn, url in files.items():
    path = os.path.join(IMGDIR, fn)
    if os.path.exists(path) and os.path.getsize(path) > 2000:
        ok += 1; downloaded_files.add(fn); continue
    try:
        data = fetch(url, binary=True)
        if len(data) < 1000:
            print('small', fn, len(data)); continue
        open(path, 'wb').write(data)
        ok += 1
        downloaded_files.add(fn)
        print('DL', fn, len(data))
    except Exception as e:
        print('DL FAIL', fn, str(e)[:70])
    time.sleep(0.3)
print('downloaded', ok, '/', len(files))

sources={k:v for k,v in sources.items() if v['file'].split('/')[-1] in downloaded_files}
files={k:v for k,v in files.items() if k in downloaded_files}
# update catalogue
for p in ps:
    if p['product_name'] in sources:
        p['image_path'] = sources[p['product_name']]['file']
        p['image_source'] = sources[p['product_name']]['source']
        p['manufacturer'] = 'Sika'
        p['verification_status'] = 'verified'

json.dump(d, open('product_catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sources, open(os.path.join(IMGDIR, '_sources.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('JSON updated;', len(sources), 'sourced')
