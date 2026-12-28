# -*- coding: utf-8 -*-
import re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
REL = 'img/products/divers/MOIGNON EN PLOMB ALL.png'
KEY = 'MOIGNON EN PLOMB'
js_path = 'js/product-catalogue.js'
js = open(js_path, encoding='utf-8').read()
start = js.find('"divers": [')
b = js.find('[', start)
dep = 0; end = b
for i in range(b, len(js)):
    if js[i] == '[': dep += 1
    elif js[i] == ']':
        dep -= 1
        if dep == 0: end = i; break
blk = js[b:end+1]
pat = re.compile(r'("name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*")((?:[^"\\]|\\.)*)(")')
cnt = [0]
def repl(m):
    if KEY in m.group(2).replace('\\"', '"').upper():
        cnt[0] += 1
        return m.group(1) + REL + m.group(4)
    return m.group(0)
new = pat.sub(repl, blk)
js = js[:b] + new + js[end+1:]
open(js_path, 'w', encoding='utf-8').write(js)
print('js updated:', cnt[0])
