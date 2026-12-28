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
def find_url(*kws):
    for kw in kws:
        hits=[u for s,u in slugs.items() if kw in s]
        if hits: return hits[0]
    return None
s=requests.Session(); s.headers['User-Agent']='Mozilla/5.0'
def page_img(u):
    try:
        r=s.get(u,timeout=30)
        if r.status_code!=200: return None
        for pat in [r'property="og:image"\s+content="([^"]+)"',r'itemprop="image"[^>]+src="([^"]+)"']:
            m=re.search(pat,r.text)
            if m: return m.group(1)
    except Exception: return None
    return None
def dl(fn,img,page):
    path=OUT+'/'+fn
    if not (os.path.exists(path) and os.path.getsize(path)>2500):
        try:
            r=s.get(img,timeout=40)
            if r.status_code==200 and len(r.content)>2500: open(path,'wb').write(r.content)
            else: print('DLFAIL',fn,r.status_code); return path
        except Exception as e: print('DLERR',fn,str(e)[:50]); return path
    sources['img/products/outillage/'+fn]={'page':page,'image':img}
    return 'img/products/outillage/'+fn

# remove failed lop files & their assignments
for bad in ['lop_18661.png','lop_16741.png','lop_21011.png','lop_240003.png']:
    p=OUT+'/'+bad
    if os.path.exists(p): os.remove(p)
    sources.pop('img/products/outillage/'+bad,None)

def setfam(f,fn,img,page):
    for c in fams.get(f,[]):
        assign[c]='img/products/outillage/'+fn
        sources['img/products/outillage/'+fn]={'page':page,'image':img}

# local copies for finishing tools
for src,dst in [('img/products/divers/lop_1866.png','platoir_dente.png'),
                ('img/products/divers/lop_1001.png','taloche.png'),
                ('img/products/divers/lop_2102.png','truelle_chat.png')]:
    if not os.path.exists(OUT+'/'+dst): shutil.copy(src,OUT+'/'+dst)
setfam('pal_mastic','platoir_dente.png','','LOP Platoir denté Pointu')
setfam('frotasse','taloche.png','','LOP Taloche rectangle Bois')
# truelle: langue de chat -> local; others -> technoquip truelle
for c in fams.get('truelle',[]):
    n=prods[c]['product_name'].upper()
    if 'LANGUE DE CHAT' in n:
        assign[c]='img/products/outillage/truelle_chat.png'
        sources['img/products/outillage/truelle_chat.png']={'page':'LOP Truelle Langue de chat','image':''}
    else:
        u=find_url('truelle')
        if u:
            img=page_img(u)
            if img:
                path=dl('tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg',img,u)
                assign[c]=path
# mesure (PERCHE) -> metre ruban
for c in fams.get('mesure',[]):
    u=find_url('metre-rubin','mesure','perche','regle')
    if u:
        img=page_img(u)
        if img:
            path=dl('tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg',img,u)
            assign[c]=path
# equerre -> coupe tube (COUPE BOULAN)
for c in fams.get('equerre',[]):
    u=find_url('coupe-tube','coupe-boulon','coupe-','scie-a-tube','coupe')
    if u:
        img=page_img(u)
        if img:
            path=dl('tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg',img,u)
            assign[c]=path
# clef a griffe -> crowbar/pince monseigneur
for c in fams.get('clef',[]):
    if 'GRIFFE' in prods[c]['product_name'].upper():
        u=find_url('pince-monseigneur','crowbar','pied-de-biche','pince-leroy','barre')
        if u:
            img=page_img(u)
            if img:
                path=dl('tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg',img,u)
                assign[c]=path
# rouleau_pe -> bache/film
for c in fams.get('rouleau_pe',[]):
    u=find_url('bache','film-polyanne','film','rouleau-peinture','laine')
    if u:
        img=page_img(u)
        if img:
            path=dl('tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg',img,u)
            assign[c]=path
# lame cutter -> local cutter image
for c in fams.get('lame_scie',[]):
    if 'CUTTER' in prods[c]['product_name'].upper():
        src='img/products/divers/lop2_x198.png'; dst=OUT+'/cutter.png'
        if not os.path.exists(dst): shutil.copy(src,dst)
        assign[c]='img/products/outillage/cutter.png'
        sources['img/products/outillage/cutter.png']={'page':'LOP Cutter WSK','image':''}

json.dump(assign,open('out_assign.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(sources,open('out_sources_raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# verify all assigned files exist
missing=[(c,p) for c,p in assign.items() if p and not os.path.exists(p)]
print('assigned',len(assign),'missing files',len(missing))
for m in missing[:20]: print('MISS',m)
