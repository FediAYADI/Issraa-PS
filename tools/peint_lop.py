# -*- coding: utf-8 -*-
import requests, re, sys, json, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
s = requests.Session(); s.headers['User-Agent'] = 'Mozilla/5.0'

CATS = [
 'finition-brosses-rouleaux/gamme-libre-service/brosses-plates',
 'finition-brosses-rouleaux/gamme-libre-service/brosses-plates-coudees',
 'finition-brosses-rouleaux/gamme-libre-service/brosses-rondes',
 'finition-brosses-rouleaux/gamme-libre-service/mini-rouleaux',
 'finition-brosses-rouleaux/gamme-libre-service/rouleaux-travaux-exterieurs',
 'finition-brosses-rouleaux/gamme-libre-service/rouleaux-travaux-interieurs',
 'finition-brosses-rouleaux/gamme-libre-service/spalter-brosses-a-peindre-a-lessiver-a-tableau',
 'finition-brosses-rouleaux/brosses/brosses-batiment',
 'finition-brosses-rouleaux/brosses/brosses-chantier',
 'finition-brosses-rouleaux/brosses/brosses-decoration',
 'finition-brosses-rouleaux/brosses/brosses-expert',
 'finition-brosses-rouleaux/brosses/brosses-tradition',
 'finition-brosses-rouleaux/brosses/brosses-entreprise',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/rouleaux-chantier',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/peintures-murs-plafonds',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/peintures-revetements-facades',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/special-sols',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/laques-peintures-decoratives-et-traitement-du-bois',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/impression-sous-couche-fixateur',
 'finition-brosses-rouleaux/rouleaux-et-mini-rouleaux/accessoires-decoratifs',
 'finition-brosses-rouleaux/montures-perches-camions-accessoires/camions-bacs-grilles-accessoires',
 'finition-brosses-rouleaux/montures-perches-camions-accessoires/montures',
 'finition-brosses-rouleaux/montures-perches-camions-accessoires/montures-mini-rouleau',
 'finition-brosses-rouleaux/montures-perches-camions-accessoires/perches',
 'plaquiste-peintre-enduiseur/jointer-enduire/couteaux-de-peintre',
 'plaquiste-peintre-enduiseur/jointer-enduire/platoirs-a-decorer-spatules',
 'plaquiste-peintre-enduiseur/voir-poncer/abrasifs-cales',
 'plaquiste-peintre-enduiseur/voir-poncer/gamme-ergoliss',
 'plaquiste-peintre-enduiseur/gamme-libre-service/outillage-preparation-des-surfaces',
 'protection/protection-des-surfaces/ruban-de-masquage',
 'protection/protection-des-surfaces/papier-film-et-ecran-de-protection',
 'gros-oeuvre/terrasser-batir-crepir/auges-seaux-bacs',
 'carreleur/jointer-nettoyer/eponges-seaux',
]

out = {}
for cat in CATS:
    u = 'https://www.outilparfait.com/fr/catalogue/' + cat
    try:
        r = s.get(u, timeout=40)
        if r.status_code != 200:
            print('FAIL', cat, r.status_code); continue
        # product cards: <a href="/fr/produits/..."> ... <img src="..."> ... <h3>title
        cards = re.findall(r'<a href="(/fr/produits/[^"]+)"[^>]*>.*?<img\s+src="([^"]+)"[^>]*alt="([^"]*)".*?<h3[^>]*>\s*(.*?)\s*</h3>', r.text, re.S)
        if not cards:
            # looser: pair product links with nearest img
            links = re.findall(r'href="(/fr/produits/[^"]+)"', r.text)
            print('NOCARDS', cat, len(set(links)))
            continue
        print('OK', cat, len(cards))
        for href, img, alt, title in cards:
            title = re.sub(r'<[^>]+>', '', title).strip()
            imgurl = 'https://www.outilparfait.com' + img if img.startswith('/') else img
            key = href
            if key not in out or not out[key].get('image'):
                out[key] = {'cat': cat, 'title': title or alt, 'card_img': imgurl, 'page': 'https://www.outilparfait.com' + href}
    except Exception as e:
        print('ERR', cat, str(e)[:80])
    time.sleep(0.3)

json.dump(out, open('peint_lop.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out))
