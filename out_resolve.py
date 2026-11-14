# -*- coding: utf-8 -*-
import json,re,sys,requests,time,os,shutil
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
OUT='img/products/outillage'; os.makedirs(OUT,exist_ok=True)
urls=json.load(open('tq_urls.json'))
slugs={}
for u in urls: slugs[u.rsplit('/',1)[-1]]=u
def find_url(*kws):
    for kw in kws:
        hits=[u for s,u in slugs.items() if kw in s]
        if hits: return hits[0]
    return None

s=requests.Session(); s.headers['User-Agent']='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120'
def page_img(u):
    try:
        r=s.get(u,timeout=30)
        if r.status_code!=200: return None
        for pat in [r'property="og:image"\s+content="([^"]+)"',r'itemprop="image"[^>]+src="([^"]+)"',r'"image":\s*"(https[^"]+)"']:
            m=re.search(pat,r.text)
            if m: return m.group(1).split('?')[0] if 'web/image' not in m.group(1) else m.group(1)
    except Exception: return None
    return None

LOP='https://www.outilparfait.com/data/medias/'
# family -> resolution spec
SPEC={
 'arrache_clou':('tq',['arrache-clou']),
 'balais':('tq',['balai-','balai ']),
 'baril':('tq',['fut-en-acier','fut-','baril','tonneau']),
 'bobine_fil':('tq',['bobine','enrouleur','devidoir']),
 'betonniere':('tq',['betonniere']),
 'bande_fibre':('tq',['bande-fibre','bande-joint','fibre-verre','fibre-de-verre']),
 'binette':('tq',['binette','sarcloir','houe','binette-jardin']),
 'boulon':('tq',['boulon','visserie']),
 'botte_plast':('tq',['botte-plastique','botte-en-caoutchouc','botte-jardin','botte']),
 'brosse_metallique':('tq',['brosse-metallique','brosse-en-acier','brosse-met']),
 'monobrosse':('tq',['monobrosse','autolaveuse','brosse-metallique']),
 'brosse_simple':('tq',['brosse-plafond','brosse-nettoyage','brosse-manuelle','brosse']),
 'brouette':('tq',['brouette']),
 'coussin_brouette':('tq',['coussin','brouette']),
 'roue_brouette':('tq',['roue-brouette','chambre-a-air','roue-de-brouette']),
 'roue_simple':('tq',['roue-simple','roue-pneumatique','roue-']),
 'rouleau_bulles':('tq',['rouleau-bulles','bulles-d-air','rouleau-air','bulles']),
 'rouleau_film':('tq',['film-etirable','film-etirable','enrouleur-film','bobine-film','film']),
 'rouleau_scotch':('tq',['scotch','ruban-adhesif','adhesif','ruban']),
 'rouleau_teflon':('tq',['teflon','rouleau-peinture','laine','peinture']),
 'rouleau_pe':('tq',['rouleau-laine','rouleau-pe','laine']),
 'burin':('tq',['burin','ciseau','pointe-a','dorex','burin-sds','ciseau-a-beton']),
 'cadenas':('tq',['cadenas']),
 'caisse_outil':('tq',['caisse-a-outils','caisse-outils','mallette','boite-a-outils']),
 'charbon':('tq',['charbon','charbon-brosse','balais-charbon']),
 'cheville':('tq',['cheville']),
 'chaine':('tq',['chaine','chainon','chaine-galvanisee']),
 'chaussure_sec':('tq',['chaussure-securite','chaussure','sabot','chaussure-de-travail']),
 'clef':('tq',['clef-a','cle-','clef','clefs']),
 'corde':('tq',['corde','cordage','ficelle']),
 'cordex':('tq',['cordex','cordeau','craie','fil-de-trace','trace','jauge']),
 'colle':('tq',['colle-tangit','colle','tangit','raticol','super-colle','adhesif-colle']),
 'coffret':('tq',['coffret','kit-outils','coffret-outils','coffret-']),
 'dame':('tq',['dame-en-fonte','dame','compacteur','enfonce-pieux','dame-manuelle']),
 'disque_diamant':('tq',['disque-diamant','disque-diam','diamant','disque-coupe-verre']),
 'disque_acier':('tq',['disque-acier','disque-meulage','disque-abrasif','disque-cut-off','disque-inox','disque-poncage','disque']),
 'disque_pierre':('tq',['disque-pierre','disque-meule','disque-aiguisage','disque']),
 'disque_inox':('tq',['disque-inox','inox','disque']),
 'disque_lamelle':('tq',['disque-lamelle','lamelle','disque']),
 'disque_poncage':('tq',['disque-poncage','poncage','disque-abrasif','disque']),
 'disque_bois':('tq',['disque-bois','disque-scie','disque']),
 'diable':('tq',['diable','sac-transport','chariot','diable-a-sacs']),
 'echafaudage':('tq',['echafaudage','echafaud','structure']),
 'ecrou':('tq',['ecrou','visserie']),
 'fil_plomb':('tq',['fil-a-plomb','plomb','fil-de-plomb']),
 'fond_joint':('tq',['fond-de-joint','joint','polyjoint','bourrelet','fond']),
 'fil_carreleur':('tq',['fil-carreleur','cordeau','trace','ligne']),
 'fourche':('tq',['fourche','fourche-jardin','fourche-bine']),
 'frotasse':('lop',LOP+'16741/style/produits_slide/16741.png','Taloche Frotasse'),
 'grillage':('tq',['grillage','grillage-soude','maille','grillage-enduit']),
 'griffe':('tq',['griffe','pince-ferrailleur','ferrailleur','pince-monseigneur','pince-a-beton']),
 'lame_scie':('tq',['lame-de-scie','lame-scie','lame-de-scie','lame']),
 'manche':('tq',['manche','manche-outil','manche-pelle','manche-balis','manche']),
 'marteau':('tq',['marteau','maillet','marteau-de-macon']),
 'masse':('tq',['masse','marteau-bec','marteau-soudeur','masse-soudeuse']),
 'meche':('tq',['meche','foret','foret-beton','foret-metal','foret-bois','foret','mèche']),
 'meule_disque':('tq',['meule','meuleuse','angle-grinder','ponceuse-angle','meule-a-disque','meule-disque']),
 'perforateur':('tq',['perforateur','marteau-piqueur','piqueur','marteau-perforateur','rotary-hammer']),
 'mecanisme':('tq',['mecanisme-chasse','chasse-d-eau','reserve-chasse','mecanisme','chasse']),
 'mini_outil':('tq',['mini-fourche','fourche','mini-pelle','pelle','rateau','jardin']),
 'niveau':('local','img/products/divers/lop_1380.png',None),
 'pal_mastic':('lop',LOP+'2115/style/produits_slide/18661.png','Platoir denté Pointu'),
 'pince':('tq',['pince-monseigneur','pince-leroy','pince','tenaille','pince-coupe']),
 'pelle':('tq',['pelle','bêche','pellete','pelle-jardin']),
 'perceuse':('tq',['perceuse-percussion','perceuse','perceuse-visseuse','visseuse','perceuse']),
 'papier_abrasif':('tq',['papier-verre','papier-abrasif','abrasif','papier']),
 'pierre_aiguiser':('tq',['pierre-a-aiguiser','pierre-affut','affut','meule-a-eau','pierre-segment','pierre']),
 'plateforme':('tq',['plateforme-monobrosse','pad-monobrosse','disque-monobrosse','brosse-monobrosse','pad','monobrosse']),
 'poulie':('tq',['poulie','palan','poulie-manuelle']),
 'raclette':('tq',['raclette','racle','raclette-plastique']),
 'rateau':('tq',['rateau','râteau','rateau-jardin','rateau-dent']),
 'scie':('tq',['scie-a-cloche','scie-cloche','scie-a-bois','scie-a-meta','scie-menuisier','scie','scie-a-dos']),
 'seau':('tq',['seau-maçon','seau-plastique','seau-cubique','seau','seau-de-chantier']),
 'secateur':('tq',['secateur','elagueur','secateur-jardin']),
 'serre':('tq',['serre-cable','serre-joint','collier-serrage','collier','serre']),
 'skimimer':('tq',['skimimer','epuisette','piscine','epuisette-piscine','skim']),
 'socle':('tq',['socle-parking','bloque-roue','parking','butoir','socle']),
 'treuil':('tq',['treuil','palan','treuil-hydraulique','treuil-manuel']),
 'superglue':('tq',['super-glue','cyano','colle-forte','supercolle']),
 'tendeur':('tq',['tendeur','tendeur-gaz','tendeur-sangle','tendeur']),
 'tamis':('tq',['tamis','tamiser','grillage-pour-tamis','tamis-cercle']),
 'tige_filetee':('tq',['tige-filetee','tige-metal','barre-filetee','filetage','tige']),
 'tuyau_gaz':('tq',['tuyau-gaz','flexible-gaz','flexible','gaz']),
 'toile':('tq',['toile-isolante','bache','toile','bâche','toile-de-protection']),
 'tournevis':('tq',['tournevis','tournevisse','coffret-tournevis','tournevis-']),
 'truelle':('lop_mix',None,None),
 'tuyau':('tq',['tuyau-arrosage','tuyau-jardin','flexible','tuyau','hose']),
 'rondelle':('tq',['rondelle','entretoise','rondelle-plate']),
 'equerre':('tq',['equerre','onglet','equerre-menuisier']),
 'crayon':('tq',['crayon','craie','trace','craie-de-menuisier']),
 'film_polyanne':('tq',['film-polyanne','film-etirable','film','bache-film']),
 'mesure':('lop',LOP+'4580/style/produits_slide/240003.png','Mesure à ruban SOFT'),
 'pioche':('tq',['pioche','pic','pioche-jardin']),
 'heat_gun':('tq',['decapeur','heat-gun','pistolet-air-chaud','decapeur-thermique','air-chaud']),
 'ponceuse':('tq',['ponceuse-carrelage','ponceuse-a-disque','ponceuse','ponceuse-excentrique']),
 'sape':('skip',None,None),
 'moquette':('tq',['moquette','tapis','isolant-sous-couche']),
 'mousse':('tq',['moquette','isolant','laine']),
 'cote_boulanger':('skip',None,None),
}

d=json.load(open('product_catalogue.json',encoding='utf-8'))
items=d if isinstance(d,list) else d.get('products') or []
fams=json.load(open('out_fams.json',encoding='utf-8'))
code2fam={}
for f,codes in fams.items():
    for c in codes: code2fam[c]=f
prods={p['code']:p for p in items if p.get('category')=='outillage'}

def truelle_img(name):
    u=name.upper()
    if 'LANGUE DE CHAT' in u: return 'local','img/products/divers/lop_2102.png','Truelle Langue de chat'
    if 'ROND' in u: return 'lop',LOP+'2072/style/produits_slide/21001.png','Truelle Ronde'
    return 'lop',LOP+'2067/style/produits_slide/21011.png','Truelle Carrée'

assign={}; sources={}; fails=[]
for code,f in code2fam.items():
    spec=SPEC.get(f,('skip',None,None))
    if spec[0]=='skip': continue
    if spec[0]=='local':
        _,lp,_=spec; assign[code]=lp; sources.setdefault(lp,{'page':'reused-local','image':''}); continue
    if spec[0]=='lop':
        fn='lop_'+os.path.basename(spec[1])
        assign[code]='img/products/outillage/'+fn
        sources['img/products/outillage/'+fn]={'page':spec[2],'image':spec[1]}
        continue
    if spec[0]=='lop_mix':
        _,lp,ti=truelle_img(prods[code]['product_name'])
        if lp.startswith('img/'):
            assign[code]=lp; sources.setdefault(lp,{'page':'reused-local','image':''})
        else:
            fn='lop_'+os.path.basename(lp)
            assign[code]='img/products/outillage/'+fn
            sources['img/products/outillage/'+fn]={'page':ti,'image':lp}
        continue
    # tq
    u=find_url(*spec[1])
    if not u: fails.append((code,f,'no-url')); continue
    img=page_img(u)
    if not img: fails.append((code,f,'no-img',u)); continue
    fn='tq_'+u.rsplit('/',1)[-1].rsplit('-',1)[0]+'.jpg'
    assign[code]='img/products/outillage/'+fn
    sources['img/products/outillage/'+fn]={'page':u,'image':img}
    time.sleep(0.15)

# download
s2=requests.Session(); s2.headers['User-Agent']='Mozilla/5.0'
done=set()
for path,meta in sources.items():
    if path.startswith('img/products/divers'): continue
    if os.path.exists(path) and os.path.getsize(path)>3000: done.add(path); continue
    img=meta.get('image')
    if not img: continue
    try:
        r=s2.get(img,timeout=40)
        if r.status_code==200 and len(r.content)>2500:
            open(path,'wb').write(r.content)
        else: print('DLFAIL',path,r.status_code,len(r.content))
    except Exception as e: print('DLERR',path,str(e)[:60])
    time.sleep(0.1)

# local copies
for code,path in assign.items():
    if path.startswith('img/products/divers'):
        dst='img/products/outillage/'+os.path.basename(path)
        if not os.path.exists(dst): shutil.copy(path,dst)
        assign[code]=dst

json.dump(assign,open('out_assign.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(sources,open('out_sources_raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('assigned',len(assign),'fails',len(fails))
for f_ in fails[:40]: print('FAIL',f_)
