# -*- coding: utf-8 -*-
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
CAT = 'polyestere'
NEXT = 'pvc'
prods = json.load(open('product_catalogue.json', encoding='utf-8'))
byname = {p['product_name']: p for p in prods if p.get('category') == CAT}
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"' + CAT + '"')
end = js.find('"' + NEXT + '"', start)
assert start > 0 and end > start
seg = js[start:end]

def unesc(s):
    return s.replace('\\"', '"').replace("\\'", "'").replace('\\\\', '\\')

pat = re.compile(r'("name": ")((?:[^"\\]|\\.)*)(",\s*\n\s*"image": ")([^"]*)(")')
count = [0]
def repl(m):
    nm = unesc(m.group(2))
    p = byname.get(nm)
    if p is None:
        return m.group(0)
    img = (p.get('image') or '').replace('\\', '\\\\').replace('"', '\\"')
    if img != m.group(4):
        count[0] += 1
        return m.group(1) + m.group(2) + m.group(3) + img + m.group(5)
    return m.group(0)

newseg = pat.sub(repl, seg)
open('js/product-catalogue.js', 'w', encoding='utf-8').write(js[:start] + newseg + js[end:])
print('updated', count[0])
