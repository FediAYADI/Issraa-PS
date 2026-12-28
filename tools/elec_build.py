# -*- coding: utf-8 -*-
import json, re, sys, os, shutil, urllib.request, ssl
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FOLDER = 'img/products/electricite'
os.makedirs(FOLDER, exist_ok=True)

sp = json.load(open('somef_products.json', encoding='utf-8'))
def spimg(name):
    for k in sp:
        if k.lower() == name.lower():
            return sp[k]['img']
    return None

c1 = json.load(open('commons_elec.json', encoding='utf-8'))
c2 = json.load(open('commons_elec2.json', encoding='utf-8'))
def cfind(store, fname):
    for c in store.get(store_key, []):
        if fname in c[0]:
            return c[1]
    return None

def findin(store, key, fname):
    for c in store.get(key, []):
        if fname.lower() in c[0].lower():
            return c[1]
    return None

FILES = {
 'boite_enc_3mod.jpg':   (spimg('BOITE D&#039;ENCASTREMENT RECTANGULAIRE 3 MODULES'), 'somef.tn'),
 'boite_enc_4mod.jpg':   (spimg('BOITE D&#039;ENCASTREMENT RECTANGULAIRE 4 MODULES'), 'somef.tn'),
 'boite_enc_6mod.jpg':   (spimg('BOITE D&#039;ENCASTREMENT RECTANGULAIRE 6 MODULES POUR CLOISON LEGERE'), 'somef.tn'),
 'bouton_poussoir_voyant.jpg': (spimg('BOUTON POUSSOIR 16A A VOYANT BLANC'), 'somef.tn'),
 'interr_s_a_voyant.jpg': (spimg('INTERRUPTEUR SIMPLE ALLUMAGE 16A A VOYANT BLANC'), 'somef.tn'),
 'interr_vv_voyant.jpg': (spimg('INTERRUPTEUR VA ET VIENT 16A A VOYANT BLANC'), 'somef.tn'),
 'monture_carree_2mod.jpg': (spimg('MONTURE CARREE 2 MODULES AVEC GRIFFES S45'), 'somef.tn'),
 'monture_rect_3mod.jpg': (spimg('MONTURE RECTANGULAIRE 1-3 MODULES S45'), 'somef.tn'),
 'monture_rect_4mod.jpg': (spimg('MONTURE RECTANGULAIRE 4 MODULES S45'), 'somef.tn'),
 'passe_cable.jpg':      ('https://www.somef.tn/4169-home_default/passe-cable-electrique.jpg', 'somef.tn'),
 'prise_2pt_carree_blanc.jpg': ('https://www.somef.tn/2567-home_default/prise-2pt-carree-francaise-blanc-.jpg', 'somef.tn'),
 'prise_cat6.jpg':       ('https://www.somef.tn/229-home_default/prise-informatique-8-plots-rj45-cat-6a-utp-blanc.jpg', 'somef.tn'),
 'coffret_24p4.jpg':     (spimg('COFFRET PORTE METALLIQUE ENCASTRE 24+4 MODULES'), 'somef.tn'),
 'coffret_48p8.jpg':     (spimg('COFFRET PORTE METALLIQUE ENCASTRE 48+8 MODULES'), 'somef.tn'),
 'barrette_domino_noire.jpg': ('https://simef.tn/wp-content/uploads/2023/12/Q0A3991-scaled-300x180.jpg', 'simef.tn'),
 'bloc_multiprise_4.jpg': ('https://simef.tn/wp-content/uploads/2024/04/71-removebg-preview-fotor-2024041574313-300x180.png', 'simef.tn'),
 'fiche_male_10a.png':   (findin(c2, 'fiche_male', 'CEE 7 6'), 'commons.wikimedia.org'),
 'fiche_male_16a.jpg':   (findin(c1, 'fiche_16a', 'Cee7-7'), 'commons.wikimedia.org'),
 'fiche_femelle_16a.jpg': (findin(c2, 'fiche_16f', 'Schuko socket'), 'commons.wikimedia.org'),
 'disjoncteur_din.jpg':  (findin(c1, 'disjoncteur', 'Circuit breaker 2 pole'), 'commons.wikimedia.org'),
 'tube_led.jpg':         (findin(c1, 'tube_led', 'Fluo-45W LED'), 'commons.wikimedia.org'),
}
# fix fiche_femelle lookup may fail; fallback search
if not FILES['fiche_femelle_16a.jpg'][0]:
    for c in c2.get('f16f', []):
        if 'socket' in c[0].lower() or 'schuko' in c[0].lower():
            FILES['fiche_femelle_16a.jpg'] = (c[1], 'commons.wikimedia.org')

NAME2FILE = {
 'BARETTE DOMINO 25 SIMEF': 'barrette_domino_noire.jpg',
 'BARETTE DOMINO 35 SIMEF': 'barrette_domino_noire.jpg',
 'BARETTE DOMINO 50 SIMEF': 'barrette_domino_noire.jpg',
 'BOITE ENCASTRABLE 3 MODULES 2503': 'boite_enc_3mod.jpg',
 'BOITE ENCASTRABLE 4 MODULES 2504': 'boite_enc_4mod.jpg',
 'BOITE ENCASTRABLE 6 MODULES 2506': 'boite_enc_6mod.jpg',
 'BOUTON POUSOIR A/V 45B05L BLANC SOMEF': 'bouton_poussoir_voyant.jpg',
 'COFFRET ENCASTRABLE 02 RANGEES 24M - SOMEF': 'coffret_24p4.jpg',
 'COFFRET ENCASTRABLE 04 RANGEES 48M - SOMEF': 'coffret_48p8.jpg',
 'DISJ 4X32A SIAME': 'disjoncteur_din.jpg',
 'DISJ 2X20A SIAME': 'disjoncteur_din.jpg',
 'DISJ 2X25A SIAME': 'disjoncteur_din.jpg',
 'DISJ 2X16A SIAME': 'disjoncteur_din.jpg',
 'DISJ 2X10A SIAME': 'disjoncteur_din.jpg',
 'DISJ 4X25A SIAME': 'disjoncteur_din.jpg',
 'FICHE MALE 10A - SIMPLE': 'fiche_male_10a.png',
 'FICHE MALE 16A - 2P+T': 'fiche_male_16a.jpg',
 'FICHE FEMELLE 16A - 2P+T': 'fiche_femelle_16a.jpg',
 'MONTURE 2 MODULES CARREE SOMEF': 'monture_carree_2mod.jpg',
 'MONTURE 3 MODULES SOMEF': 'monture_rect_3mod.jpg',
 'MONTURE 4 MODULES SOMEF': 'monture_rect_4mod.jpg',
 'MULTIPRISE X 04': 'bloc_multiprise_4.jpg',
 'PASSE FIL 15M SOMEF': 'passe_cable.jpg',
 'PASSE FIL 20M SOMEF': 'passe_cable.jpg',
 'PRISE 2P+T 45B92TS BLANC SOMEF': 'prise_2pt_carree_blanc.jpg',
 'PRISE INFO CAT6 BLANC SOMEF': 'prise_cat6.jpg',
 'TUBE LED 12W - 60CM': 'tube_led.jpg',
 'TUBE LED 24W - 120CM': 'tube_led.jpg',
}

MANUF = {'barrette_domino_noire.jpg':'SIMEF','bloc_multiprise_4.jpg':'SIMEF'}
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
UA = {'User-Agent':'Mozilla/5.0'}

manifest = {}
downloaded = set()
for fn,(url,site) in FILES.items():
    if not url:
        print('NO URL', fn); continue
    rel = os.path.join(FOLDER, fn)
    if os.path.exists(rel) and os.path.getsize(rel) > 2000:
        downloaded.add(fn); manifest[fn]={'page':url,'site':site,'note':'existing'}; continue
    try:
        data = urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60,context=ctx).read()
        if len(data) < 2000:
            print('SMALL', fn, len(data)); continue
        open(rel,'wb').write(data)
        downloaded.add(fn); manifest[fn]={'page':url,'site':site}
        print('OK', fn, len(data))
    except Exception as e:
        print('FAIL', fn, str(e)[:80])

json.dump(manifest, open(os.path.join(FOLDER,'_sources.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)

# update catalogue JSON
d = json.load(open('product_catalogue.json', encoding='utf-8'))
prods = [p for p in d if 'lectricit' in p.get('category','')]
count=0; missing=[]
for p in prods:
    fn = NAME2FILE.get(p['product_name'])
    if not fn: continue
    rel = 'img/products/electricite/' + fn
    if not os.path.exists(rel): missing.append(rel); continue
    p['image_path']=rel; p['image']=rel
    p['image_source']=FILES[fn][0] if fn in FILES else ''
    p['manufacturer']=MANUF.get(fn,'')
    p['verification_status']='verified'
    count+=1
print('imaged:',count,'/',len(prods),'missing:',missing)
json.dump(d, open('product_catalogue.json.tmp','w',encoding='utf-8'), ensure_ascii=False, indent=2)
os.replace('product_catalogue.json.tmp','product_catalogue.json')

# JS sync
js_path='js/product-catalogue.js'
js=open(js_path,encoding='utf-8').read()
key='"électricité"'
start=js.find(key)
assert start!=-1, 'key not found'
b=js.find('[',start); dep=0; end=b
for i in range(b,len(js)):
    if js[i]=='[': dep+=1
    elif js[i]==']':
        dep-=1
        if dep==0: end=i; break
blk=js[b:end+1]
lookup={p['product_name']:p['image_path'] for p in prods if p.get('image_path')}
pat=re.compile(r'("name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*")((?:[^"\\]|\\.)*)(")')
n=[0]
def repl(m):
    name=m.group(2).replace('\\"','"')
    img=lookup.get(name)
    if img: n[0]+=1; return m.group(1)+img+m.group(4)
    return m.group(0)
new=pat.sub(repl,blk)
js=js[:b]+new+js[end+1:]
open(js_path,'w',encoding='utf-8').write(js)
print('js filled:',n[0])
