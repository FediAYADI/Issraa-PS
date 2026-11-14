# -*- coding: utf-8 -*-
"""Probe tun.sika.com + gbr.sika.com for remaining blank SIKA products."""
import json, re, urllib.request, ssl, unicodedata, time, sys

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36'}

def fetch(u, binary=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40, context=ctx)
    d = r.read()
    return d if binary else d.decode('utf-8', 'replace')

def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.lower()
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = re.sub(r'[^a-z0-9]+', '-', s)
    return re.sub(r'-+', '-', s).strip('-')

COLOR = {'blanc','gris','noir','transparent','cendre','perle','sable','terre','anthracite','beige','blanche','grise','noire','ivoire','agata','snow','nature','white','gris-ral-7035','ral-7035','ral-7040','j15','g10','b68','g50','t20','t50','c19','c234','c229','c269','v14','manhattan','ice','light-grey','light-sand','mahogany','caramel','graphite','pine','maple-wood','oak-wood','cedar','tortora','ash','sand','brown','dark-brown','amaranath','jasmin','silver','total-black','be-wood','pergamon','manhattan'}
PACK = {'sac','seau','kit','bidon','fut','cartouche','poche','tube','dose','rouleau','boite','de','la','le','ml','kg','gr','l','g','m','cmx','*','x'}

def slug_variants(name):
    """Return candidate slugs, most specific first."""
    base = norm(name)
    toks = [t for t in base.split('-') if t and t not in PACK]
    # progressive trims: full, minus colors, minus trailing tokens
    vars_ = []
    seen = set()
    for cut in range(0, 5):
        cand = toks[:len(toks)-cut] if cut else toks
        # also strip color tokens anywhere for shorter variant
        s = '-'.join(cand)
        if s and s not in seen:
            seen.add(s); vars_.append(s)
        # variant without color tokens
        s2 = '-'.join(t for t in cand if t not in COLOR)
        if s2 and s2 != s and s2 not in seen:
            seen.add(s2); vars_.append(s2)
    return vars_

def title_of(h):
    m = re.search(r'<title>(.*?)</title>', h, re.S|re.I)
    return re.sub(r'\s+',' ',m.group(1)).strip() if m else ''

def tun_image(slug):
    """Fetch tun product page, return (title, image_url) or None."""
    for pre in ['/fr/construction/', '/fr/']:
        u = 'https://tun.sika.com' + pre + slug + '.html'
        try:
            h = fetch(u)
        except Exception:
            continue
        if len(h) < 20000:
            continue
        t = title_of(h)
        imgs = re.findall(r'https://dynamicmedia\.sika\.com/[^"\'<>\s]+', h)
        good = None
        for i in imgs:
            i = i.replace('&amp;','&')
            if 'no-image' in i or 'logo' in i.lower(): continue
            good = i.split('?')[0] + ('?width=800&height=800' if 'width=' not in i else i)
            break
        if good:
            return t, good, u
    return None

def main():
    d = json.load(open('product_catalogue.json', encoding='utf-8'))
    blanks = [p['product_name'] for p in d
              if 'sika' in str(p.get('category','')).lower() and not p.get('image_path')]
    gbr_urls = json.load(open('gbr_products_sitemap.json'))
    gbr = {}
    for u in gbr_urls:
        s_ = u.rstrip('/').split('/')[-1].replace('.html','')
        if s_ and s_ != 'products' and (s_ not in gbr or '/en/construction/' in u):
            gbr[s_] = u
    out = {}
    for name in blanks:
        hit = None
        for slug in slug_variants(name):
            # require slug to contain a digit or be >= 6 chars to avoid junk
            if len(slug) < 6 and not re.search(r'\d', slug):
                continue
            r = tun_image(slug)
            if r:
                hit = ('tun', slug, r)
                break
            if slug in gbr:
                hit = ('gbr', slug, gbr[slug])
                break
        if hit:
            out[name] = hit
            print('HIT', name, '=>', hit[0], hit[1])
        else:
            print('MISS', name)
        sys.stdout.flush()
    json.dump({k: {'src': v[0], 'slug': v[1], 'page': v[2][2] if v[0]=='tun' else v[2], 'title': v[2][0] if v[0]=='tun' else '', 'img': v[2][1] if v[0]=='tun' else ''} for k,v in out.items()},
              open('sika_probe2_hits.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('total hits:', len(out), '/', len(blanks))

if __name__ == '__main__':
    main()
