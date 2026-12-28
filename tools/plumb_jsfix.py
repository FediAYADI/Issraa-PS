# -*- coding: utf-8 -*-
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pb = {p['product_name']: p for p in prods if p.get('category') == 'plomberie'}

js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"plomberie"')
end = js.find('"polyestere"', start)
assert start > 0 and end > start
seg = js[start:end]

def esc(s):
    return s.replace('\\', '\\\\').replace("'", "\\'")

def unesc(s):
    return s.replace('\\"', '"').replace("\\'", "'").replace('\\\\', '\\')

pat = re.compile(r'("name": ")((?:[^"\\]|\\.)*)(",\s*\n\s*"image": ")([^"]*)(")')
count = [0]
def repl(m):
    nm = unesc(m.group(2))
    p = pb.get(nm)
    if p is None:
        return m.group(0)
    img = esc(p.get('image') or '')
    if img != m.group(4):
        count[0] += 1
        return m.group(1) + m.group(2) + m.group(3) + img + m.group(5)
    return m.group(0)

newseg = pat.sub(repl, seg)
js2 = js[:start] + newseg + js[end:]
open('js/product-catalogue.js', 'w', encoding='utf-8').write(js2)
print('updated', count[0])
