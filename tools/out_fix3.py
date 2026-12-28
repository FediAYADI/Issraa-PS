# -*- coding: utf-8 -*-
import json,re,sys,requests,time,os,shutil
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
OUT='img/products/outillage'
assign=json.load(open('out_assign.json',encoding='utf-8'))
sources=json.load(open('out_sources_raw.json',encoding='utf-8'))
fams=json.load(open('out_fams.json',encoding='utf-8'))
d=json.load(open('product_catalogue.json',encoding='utf-8'))
items=d if isinstance(d,list) else d.get('products') or []
prods={p['code']:p for p in items if p.get('category')=='outillage'}
urls=json.load(open('tq_urls.json'))
slugs={u.rsplit('/',1)[-1]:u for u in urls}
s=requests.Session(); s.headers['User-Agent']='Mozilla/5.0'
_ic={}
def page_img(u):
    if u in _ic: return _ic[u]
    try:
        r=s.get(u,timeout=30)
        if r.status_code!=200: _ic[u]=None; return None
        for pat in [r'property="og:image"\s+content="([^"]+)"',r'itemprop="image"[^>]+src="([^"]+)"']:
            m=re.search(pat,r.text)
            if m: _ic[u]=m.group(1); return m.group(1)
    except Exception: pass
    _ic[u]=None; return None
def slug_url(substr):
    hits=[u for sl,u in slugs.items() if substr in sl]
    return hits[0] if hits else None
def resolve_url(code,u):
    if not u: return
    img=page_img(u)
    if not img: print('NOIMG',code,u); return
    fn='tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg'
    path=OUT+'/'+fn
    if not (os.path.exists(path) and os.path.getsize(path)>2500):
        try:
            r=s.get(img,timeout=40)
            if r.status_code==200 and len(r.content)>2500: open(path,'wb').write(r.content)
            else: print('DLFAIL',fn,r.status_code); return
        except Exception as e: print('DLERR',fn,str(e)[:50]); return
    assign[code]='img/products/outillage/'+fn
    sources['img/products/outillage/'+fn]={'page':u,'image':img}
def clearfam(f):
    for c in fams.get(f,[]): assign.pop(c,None)

# --- marteau: split hand hammer vs rubber mallet vs perforator ---
for c in fams.get('marteau',[]):
    n=prods[c]['product_name'].upper()
    if 'PERFORATEUR' in n or 'PIQUER' in n or 'PIQUEUR' in n:
        u=slug_url('perforateur') or slug_url('piqueur') or slug_url('marteau-perforateur')
    elif 'CAOUTCHOUC' in n or 'MAILLET' in n:
        u=slug_url('maillet-en-caoutchouc')
    else:
        u=slug_url('marteau-arrache-clou') or slug_url('marteau-de-macon') or slug_url('marteau-')
    resolve_url(c,u)
# --- scie sub-split ---
for c in fams.get('scie',[]):
    n=prods[c]['product_name'].upper()
    if 'CLOCHE' in n: u=slug_url('coffret-scie-a-cloche') or slug_url('scie-cloche')
    elif 'METAUX' in n or 'DOS' in n: u=slug_url('bras-de-scie-a-metaux') or slug_url('scie-a-main')
    else: u=slug_url('cadre-de-scie-a-main') or slug_url('scie-a-main') or slug_url('scie-')
    resolve_url(c,u)
# --- lame scie ---
for c in fams.get('lame_scie',[]):
    n=prods[c]['product_name'].upper()
    if 'CUTTER' in n: continue  # already local cutter
    u=slug_url('lame-scie-a-metaux') or slug_url('lame-de-scie-bimetal') or slug_url('lame-de-scie')
    resolve_url(c,u)
# --- disques ---
DISQ={'disque_acier':'disque-a-tronconner-carbide','disque_bois':'disque-a-tronconner-carbide','disque_pierre':'disque-pour-beton-et-pierres','disque_inox':'disque-a-tronconner-inox','disque_poncage':'plateau-de-poncage','disque_lamelle':'disque-abrasif-a-lamelles','disque_diamant':'disque-diamant-'}
for f,k in DISQ.items():
    clearfam(f)
    u=slug_url(k)
    if not u and k.endswith('-'): u=slug_url(k[:-1])
    for c in fams.get(f,[]): resolve_url(c,u)
# bande fibre -> grillage roll
for c in fams.get('bande_fibre',[]):
    u=slug_url('grillage-lapin') or slug_url('grillage-')
    resolve_url(c,u)
# clef sub-split
for c in fams.get('clef',[]):
    n=prods[c]['product_name'].upper()
    if 'GRIFFE' in n: u=slug_url('cle-a-griffe')
    elif 'MOLETTE' in n: u=slug_url('cle-a-molette')
    elif 'PIPE' in n: u=slug_url('cle-a-pipe') or slug_url('cle-')
    else: u=slug_url('cle-mixte') or slug_url('cle-plate') or slug_url('cle-')
    resolve_url(c,u)
# monobrosse / plateforme pads
for c in fams.get('monobrosse',[]):
    n=prods[c]['product_name'].upper()
    if 'PLATEAU' in n or 'PAD' in n: u=slug_url('pad-microfibre') or slug_url('pads-karcher')
    else: u=slug_url('brosse-bbc') or slug_url('brosse-a-tige') or slug_url('brosse-a-manche')
    resolve_url(c,u)
for c in fams.get('plateforme',[]):
    u=slug_url('pad-microfibre') or slug_url('pads-karcher') or slug_url('monobrosse')
    resolve_url(c,u)
# brosse_simple keep, balais fix
for c in fams.get('balais',[]):
    u=slug_url('balai-principal') or slug_url('balai-serpillere') or slug_url('balai-')
    resolve_url(c,u)
# charbon
for c in fams.get('charbon',[]):
    u=slug_url('jeux-charbons') or slug_url('charbons-pour')
    resolve_url(c,u)
# pince sub-split
for c in fams.get('pince',[]):
    n=prods[c]['product_name'].upper()
    if 'DENUDAGE' in n: u=slug_url('pince-coupe-fil-et-denuder') or slug_url('pince-universelle')
    elif 'UNIVERSELLE' in n: u=slug_url('pince-universelle')
    elif 'SERRE' in n: u=slug_url('collier-de-serrage') or slug_url('pince-universelle')
    elif 'COUPANTE' in n or 'COUP' in n: u=slug_url('pince-coupe')
    else: u=slug_url('pince-universelle') or slug_url('pince-')
    resolve_url(c,u)
# pelle
for c in fams.get('pelle',[]):
    u=slug_url('outil-pelle-iso') or slug_url('pelle-plastique') or slug_url('pelle-')
    resolve_url(c,u)
# tamis
for c in fams.get('tamis',[]):
    u=slug_url('tamis-pour-filtre') or slug_url('tamis')
    resolve_url(c,u)
# direct assignments for singles
DIRECT={
 'socle':'butee-de-roue','fil_plomb':'plomb-macon','dame':'massette-ronde','mesure':'ruban-de-mesure',
 'toile':'bache-plastique','chaussure_sec':'chaussure-de-securite-malbek','binette':'binette-de-jardin',
 'coffret':'coffret-12-meches','pierre_aiguiser':'pierre-affutage-valex','rouleau_teflon':'rouleau-teflon-12m',
 'equerre':'coupe-tube-acier','fil_carreleur':'kit-cordeau-traceur','treuil':'treuil-manuel',
 'poulie':'poulie-a-cable','tuyau_gaz':'flexible-gaz','tuyau':'tuyau-jardin-d-arrosage',
 'caisse_outil':'caisse-a-outils-nettuno','rateau':'rateau-14-dents','secateur':'secateur-jardin',
 'ecrou':'ecrou-hexagonal','cadenas':'cadenas-laiton','echer':'','grillage':'grillage-lapin',
 'bobine_fil':'bobine-fil-barbele','rouleau_pe':'bache-plastique','tournevis':'coffret-tournevis',
 'raclette':'raclette-vitre','meule_disque':'meuleuse-d-angle','meche':'meche-sds-granite',
 'betonniere':'betonniere-electrique','diable':'chariot-diable','echafaudage':'echafaudage',
 'tige_filetee':'tige-filetee','chaine':'chaine-','serre':'serre-cable','fond_joint':'',
 'fourche':'',
}
for f,k in DIRECT.items():
    if not k: 
        for c in fams.get(f,[]): assign.pop(c,None)
        continue
    if f=='echafaudage': u=slug_url('echafaudage-') or slug_url('echafaudage')
    elif f=='chaine': u=slug_url('chaine-galvanisee') or slug_url('chaine-acier') or slug_url('chaine-')
    elif f=='serre': u=slug_url('serre-cable') or slug_url('serre-joint')
    else: u=slug_url(k)
    if not u: print('NOURL',f,k); continue
    for c in fams.get(f,[]): resolve_url(c,u)
# brouette external: commons wheelbarrow
try:
    r=s.get('https://commons.wikimedia.org/w/api.php',params={'action':'query','generator':'search','gsrsearch':'wheelbarrow filetype:bitmap','gsrnamespace':6,'gsrlimit':5,'prop':'imageinfo','iiprop':'url|size|mime','iiurlwidth':900,'format':'json'},timeout=30)
    for p in r.json().get('query',{}).get('pages',{}).values():
        ii=p.get('imageinfo',[{}])[0]
        if ii.get('width',0)>600:
            u=ii.get('thumburl') or ii.get('url')
            fn='wheelbarrow.jpg'; path=OUT+'/'+fn
            rr=s.get(u,timeout=40)
            if rr.status_code==200 and len(rr.content)>2500:
                open(path,'wb').write(rr.content)
                for c in fams.get('brouette',[]):
                    assign[c]='img/products/outillage/'+fn
                    sources['img/products/outillage/'+fn]={'page':'https://commons.wikimedia.org/','image':u}
                print('wheelbarrow ok',p.get('title'))
            break
except Exception as e: print('wheelbarrow err',e)

json.dump(assign,open('out_assign.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(sources,open('out_sources_raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
missing=[(c,p) for c,p in assign.items() if p and not os.path.exists(p)]
print('assigned',len(assign),'missing',len(missing))
for m in missing[:15]: print('MISS',m)
# unassigned codes
un=[c for c in prods if c not in assign]
print('unassigned',len(un),[prods[c]['product_name'] for c in un][:20])
