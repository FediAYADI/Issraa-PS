# -*- coding: utf-8 -*-
import json,sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
d=json.load(open('product_catalogue.json',encoding='utf-8'))
items=d if isinstance(d,list) else d.get('products') or []
prods=[p for p in items if p.get('category')=='outillage']

RULES=[
 ('arrache_clou',['ARRACHE-CLOU','ARRACHE CLOU']),
 ('balais',['BALAIS','BALAI ']),
 ('baril',['BARIL','FUT ']),
 ('bobine_fil',['BOBINE']),
 ('betonniere',['BETONNIERE']),
 ('bande_fibre',['BANDE FIBRE','FIBRE DE VERRE']),
 ('binette',['BINETTE','SARCLAGE','BINETTE']),
 ('boulon',['BOULON']),
 ('botte_plast',['BOTTE PLASTIQUE','BOTTE EN PLASTIQUE']),
 ('brosse_metallique',['BROSSE METAL','BROSSE EN ACIER','KIT BROSSE']),
 ('monobrosse',['MONOBROSSE','AUTOLAVEUSE']),
 ('brosse_simple',['BROSSE NETT','BROSSE PLAFONNIER','BROSSE DE ']),
 ('brouette',['BROUETTE']),
 ('coussin_brouette',['COUSSINET']),
 ('roue_brouette',['ROUE DE BROUETTE','ROUE BROUETTE','CHAMBRE A AIR']),
 ('roue_simple',['ROUE SIMPLE','ROUE A/ROUL','ROUE NOIR']),
 ('rouleau_bulles',['BULLES D','ROULEAU BULLES']),
 ('rouleau_film',['FILM ETIRABLE','FILM POLYANNE']),
 ('rouleau_scotch',['SCOTCH','RUBAN ']),
 ('rouleau_teflon',['TEFLON']),
 ('rouleau_pe',['ROULEAU PE','LAINE']),
 ('burin',['BURIN','TUBE BARGATERRE']),
 ('cadenas',['CADENAS']),
 ('caisse_outil',['CAISSE A OUTIL','MALLETTE']),
 ('charbon',['CHARBON']),
 ('cheville',['CHEVILLE']),
 ('chaine',['CHAINE GALVANISEE','CHAINE ']),
 ('chaussure_sec',['CHAUSSURE']),
 ('clef',['CLEF','CLE A ','JEUX DE CLEF']),
 ('corde',['CORDE MACON','CORDE ','CORDAGE','BOBINE FIL']),
 ('cordex',['CORDEX','CORDAGE']),
 ('colle',['COLLE TANGIT','RATICOL','SUPER GLUE','COLLE ']),
 ('coffret',['COFFRET']),
 ('dame',['DAME EN FONTE','DAME ']),
 ('disque_poncage',['PONCAGE','DISQUE PONCAGE']),
 ('disque_diamant',['DISQUE DIAM','DISQUE A DIAMANT','DISQUE DIAMOND']),
 ('disque_acier',['DISQUE ACIER','DISQUE A ACIER']),
 ('disque_pierre',['DISQUE PIERRE']),
 ('disque_lamelle',['LAMELLE']),
 ('disque_inox',['DISQUE INOX']),
 ('disque_bois',['DISQUE BOIS']),
 ('diable',['DIABLE']),
 ('echafaudage',['ECHAFAUDAGE','STRUCTURE PETIT MODEL','STRUCTURE ']),
 ('ecrou',['ECROU']),
 ('fil_plomb',['FIL A PLOMB']),
 ('fond_joint',['FOND DE JOINT']),
 ('fil_carreleur',['FIL DE CARRELEUR']),
 ('fourche',['FOURCHE']),
 ('frotasse',['FROTASSE']),
 ('grillage',['GRILLAGE']),
 ('griffe',['GRIFFE']),
 ('lame_scie',['LAME DE SCIE','LAME A METAL','LAME CUTER','RECHARGE CUTTER']),
 ('manche',['MANCHE ']),
 ('marteau',['MARTEAU','MAILLET']),
 ('masse',['MASSE ']),
 ('meche',['MECHE ']),
 ('meule_disque',['MEULE A DISQUE','MEULE ']),
 ('perforateur',['PERFORATEUR','PIQUEUR','PIQUER','MARTEAU PIQ']),
 ('mecanisme',['MECANISME','CHASSE A TIRETTE']),
 ('mini_outil',['MINI FOURCHE','MINI PELLE','MINI RATEAU']),
 ('niveau',['NIVEAU']),
 ('pal_mastic',['PALETTE MASTIC','PALETT','PALA ']),
 ('pince',['PINCE ','PINCE A','PINCE UNIVERSELLE','PINCE SERRE','PINCE DENUDAGE','PINCE COUPANTE']),
 ('pelle',['PELLE ','PELE ']),
 ('perceuse',['PERCEUSE','VISSEUSE']),
 ('papier_abrasif',['PAPIER RESINE','PAPIER VERRE']),
 ('pierre_aiguiser',['PIERRE SEGMENT']),
 ('plateforme',['PLATEAU MONOBROSSE','PLATEAU ']),
 ('poulie',['POULIE']),
 ('raclette',['RACLETTE']),
 ('rateau',['RATEAU']),
 ('scie',['SCIE ']),
 ('seau',['SEAU ','SEAU DE']),
 ('secateur',['SECATEUR']),
 ('serre',['SERRE-CABLE','SERRE-JOINT']),
 ('skimimer',['SKIMMER','LINER']),
 ('socle',['SOCLE DE PARKING','SOCLE']),
 ('treuil',['TREUIL']),
 ('superglue',['SUPER GLUE']),
 ('tendeur',['TENDEUR']),
 ('tamis',['TAMIS']),
 ('tige_filetee',['TIGE FILTEE','TIGE ']),
 ('tuyau_gaz',['TUBEAU A GAZ','TUYEAU A GAZ']),
 ('toile',['TOILE ISOLANT','FILM POLYANNE']),
 ('tournevis',['TOURNEVIS']),
 ('truelle',['TRUELLE']),
 ('tuyau',['TUYEAU RENFORCE','TUYEAU CHANTIER','TUYEAU CRISTAL','TUYEAU ']),
 ('rondelle',['RONDELLE']),
 ('equerre',['COUPE BOULAN']),
 ('sape',['SAPE ']),
 ('crayon',['CRAYON']),
 ('film_polyanne',['FILM POLYANNE']),
]
# order matters: longer/more specific first — rules list already roughly ordered
fams=defaultdict(list)
for p in prods:
    u=p['product_name'].upper()
    f=None
    for name,kws in RULES:
        if any(k in u for k in kws): f=name; break
    fams[f or 'OTHER'].append(p)
print('families',len(fams))
for f,ps in sorted(fams.items(),key=lambda x:-len(x[1])):
    print(f'{f:22} {len(ps):3} | {ps[0]["product_name"][:65]}')
json.dump({f:[p['code'] for p in ps] for f,ps in fams.items()},open('out_fams.json','w',encoding='utf-8'),ensure_ascii=False)
