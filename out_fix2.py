# -*- coding: utf-8 -*-
import json,re,sys,requests,time,os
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
def find_url(kws,excl=()):
    cands=[]
    for kw in kws:
        for sl,u in slugs.items():
            if kw in sl and not any(e in sl for e in excl): cands.append(u)
    return cands[0] if cands else None
_imgcache={}
def page_img(u):
    if u in _imgcache: return _imgcache[u]
    try:
        r=s.get(u,timeout=30)
        if r.status_code!=200: _imgcache[u]=None; return None
        for pat in [r'property="og:image"\s+content="([^"]+)"',r'itemprop="image"[^>]+src="([^"]+)"']:
            m=re.search(pat,r.text)
            if m: _imgcache[u]=m.group(1); return m.group(1)
    except Exception: pass
    _imgcache[u]=None
    return None
def resolve(code,u):
    if not u: return
    img=page_img(u)
    if not img: return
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

# fam -> (keywords, exclusions)
FIX={
 'boulon':(['boulon-','vis-boulon','boulon-inox','boulon-hex'],'boulonneuse'),
 'balais':(['balai-','balai '],'aspirateur|karcher|balai-serpillere'),
 'brosse_simple':(['brosse-plafond','brosse-nettoyage','brosse-manuelle','goupillon','brosse-'],'aspirateur|monobrosse|metallique|brosse-a-lessiver'),
 'monobrosse':(['monobrosse','autolaveuse'],'bras|support'),
 'brouette':(['brouette-en','brouette-plastique','brouette-metallique','brouette-','brouette '],'roue'),
 'grillage':(['grillage-enduit','grillage-soude','grillage-dore','grillage-','grillage '],'bobine|tamis'),
 'bobine_fil':(['bobine-fil','fil-macon','bobine-fil','enrouleur-fil'],'grillage'),
 'meche':(['meche-beton','meche-sds','foret-beton','foret-sds','foret-metal','foret-bois','meche-','foret-'],'coffret'),
 'charbon':(['balais-charbon','charbon-moteur','charbon-outil','charbon-'],'filtre|cartouche'),
 'tendeur':([],[]),  # leave unassigned -> will clear below
 'socle':(['butoir','bloque-roue','parkin','socle-parking','roue-butoir'],''),
 'clef':(['clef-a','clefs','cle-a-','cle-','cle '],'couvercle|navette|panique'),
 'fil_plomb':(['fil-a-plomb','fil-de-plomb'],'chalumeau|plombier'),
 'fond_joint':(['fond-de-joint','bourrelet','joint-plastique','fond-joint'],'coffret|tore|o-ring'),
 'coffret':(['coffret-meches','coffret-outils','coffret-tournevis','coffret-','mallette'],'circlips|joints'),
 'marteau':(['marteau-de-macon','marteau-bat','marteau-','maillet','marteau '],'chocs|perforateur|piqueur|clou'),
 'chaine':(['chaine-galvanisee','chaine-acier','chaine-','chaine '],'tronconneuse|oregon|elastique'),
 'corde':(['corde-macon','corde-chanvre','corde-','corde '],'elastique|crochet'),
 'dame':(['dame-en-fonte','dame-manuelle','dame-','dame '],'sauteuse|moteur'),
 'baril':(['fut-en-acier','fut-metallique','fut-','baril','tonneau'],'elingue|sangle'),
 'poulie':(['poulie-a-chaine','poulie-manuelle','poulie-','poulie '],'crochet|support'),
 'fourche':(['fourche-jardin','fourche-bine','fourche-','fourche '],'cle-a'),
 'pelle':(['pelle-jardin','pelle-bêche','bêche','pelle-','pelle '],'coffret|piston'),
 'pince':(['pince-coupe','pince-universelle','pince-monseigneur','tenaille','pince-','pince '],'cliquet|sertissage|circlip'),
 'cadenas':(['cadenas-laiton','cadenas-disc','cadenas-','cadenas '],'velo|antivol'),
 'ecrou':(['ecrou-hex','ecrou-inox','ecrou-','ecrou '],'adaptateur'),
 'tamis':(['tamis-','tamis ','tamiser'],'filtre|filete'),
 'disque_bois':(['disque-bois','disque-cut-off-bois','disque-scie-bois','disque-'],'aluminium|inox|diamant|acier|poncage'),
 'disque_acier':(['disque-cut-off','disque-acier','disque-meulage','disque-inox','disque-'],'diamant|bois|lamelle|poncage|cadenas'),
 'disque_inox':(['disque-inox','disque-poncage-inox','disque-'],'cadenas|diamant|bois|acier|lamelle'),
 'disque_pierre':(['disque-pierre','disque-meule','disque-aiguisage','disque-'],'diamant|inox|lamelle|bois|poncage'),
 'disque_poncage':(['disque-poncage','poncage','disque-diamant-poncage','disque-'],'base|support|cadenas'),
 'bande_fibre':(['bande-fibre','bande-joint','joint-fibre','fibre-verre','bande-'],'maillet|manche'),
 'skimmer':(['skimmer','epuisette','pre-ecumoire','piscine-','piscine '],'pompe|filtre'),
 'treuil':(['treuil-hydraulique','treuil-manuel','treuil-','treuil ','palan'],'bras|support|potence'),
 'rouleau_teflon':(['teflon','rouleau-peinture','laine','peinture'],'graisse'),
 'rouleau_pe':(['bache-plastique','film-polyanne','film-etirable','rouleau-pe','laine'],'graisse'),
 'tournevis':(['coffret-tournevis','tournevis-','tournevis ','tournevisse'],'electronique'),
 'lame_scie':(['lame-de-scie-bois','lame-scie-bois','lame-de-scie','lame-scie','lame-','scie-'],'cloche|cutter'),
 'scie':(['scie-a-bois','scie-bois','scie-menuisier','scie-a-dos','scie-','scie '],'cloche|cutter'),
 'raclette':(['raclette-plastique','racle','raclette-','raclette '],'mini|cuisine'),
 'caisse_outil':(['caisse-a-outils','caisse-outils','boite-a-outils','mallette-outils'],'mecanicien'),
 'pierre_aiguiser':(['pierre-a-aiguiser','pierre-affut','pierre-segment','affut','meule-a-eau'],'valex'),
 'meule_disque':(['meuleuse-d-angle','angle-grinder','meule-a-disque','meuleuse','meule-','ponceuse-angle'],'coffret'),
 'perforateur':(['marteau-perforateur','marteau-piqueur','perforateur','piqueur','rotary-hammer'],'coffret|mecanisme'),
 'plateforme':(['plateforme-monobrosse','pad-monobrosse','disque-monobrosse','brosse-monobrosse','pad-','monobrosse'],'bras|support'),
 'chaussure_sec':(['chaussure-securite','chaussure-s1','chaussure-de-travail','chaussure-','sabot'],'otavite'),
 'binette':(['binette-jardin','binette-','binette ','houe','sarcloir'],'tolsen'),
 'rateau':(['rateau-jardin','rateau-dent','rateau-','rateau ','râteau'],'tolsen'),
 'secateur':(['secateur-jardin','secateur-','secateur ','elagueur'],'ciseaux|jeux'),
 'tuyau':(['tuyau-arrosage','tuyau-jardin','tuyau-renforce','tuyau-chantier','tuyau-cristal','tuyau-','hose'],'devidoir|enrouleur'),
 'tuyau_gaz':(['tuyau-gaz','flexible-gaz','flexible-','gaz-'],'gaziniere'),
 'toile':(['toile-isolante','toile-de-protection','bache-isolante','bache-','toile-','toile '],'plastique'),
 'crayon':(['crayon-de-chantier','crayon-','crayon ','craie-de-menuisier','craie-'],'chanpentier'),
 'equerre':(['coupe-tube','coupe-boulon','coupe-','scie-a-tube'],'pvc'),
 'fil_carreleur':(['cordeau-de-tracage','cordeau','fil-de-carreleur','trace','ligne-'],'tracage'),
 'fond_joint2':([],[]),
}
# clear bad assigns first for FIX fams
for f in FIX:
    for c in fams.get(f,[]):
        old=assign.get(c)
        if old and old.startswith('img/products/outillage/') and old not in sources.get(old,{}).get('page',''):
            pass
        assign.pop(c,None)

for f,(kws,excl) in FIX.items():
    if not kws: 
        for c in fams.get(f,[]): assign.pop(c,None)
        continue
    u=find_url(kws,excl.split('|') if excl else ())
    if not u:
        print('NOURL',f); continue
    for c in fams.get(f,[]):
        resolve(c,u); time.sleep(0.05)

json.dump(assign,open('out_assign.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(sources,open('out_sources_raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
missing=[(c,p) for c,p in assign.items() if p and not os.path.exists(p)]
print('assigned',len(assign),'missing',len(missing))
for m in missing[:15]: print('MISS',m)
