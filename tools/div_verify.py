# -*- coding: utf-8 -*-
import json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
d = json.load(open('product_catalogue.json', encoding='utf-8'))
outs = [p for p in d if p.get('category') == 'divers']
im = [p for p in outs if p.get('image_path')]
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"divers": ['); b = js.find('[', start); dep = 0; end = b
for i in range(b, len(js)):
    if js[i] == '[': dep += 1
    elif js[i] == ']':
        dep -= 1
        if dep == 0: end = i; break
blk = js[b:end+1]
pat = re.compile(r'"name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*"((?:[^"\\]|\\.)*)"')
entries = pat.findall(blk)
print('js entries', len(entries), 'js imaged', sum(1 for _, i in entries if i))
jmap = {n.replace('\\"', '"'): i for n, i in entries}
mism = [p['product_name'] for p in outs if jmap.get(p['product_name'], '') != p.get('image_path', '')]
print('mismatches', len(mism), mism[:10])
miss = [p['image_path'] for p in im if not os.path.exists(p['image_path'])]
print('missing files', len(miss), miss[:5])
blank = [p['product_name'] for p in outs if not p.get('image_path')]
print('blank', len(blank))
for n in blank: print('  -', n)
bad = []
for p in im:
    if p.get('image_source') != 'user-provided': continue
    h = open(p['image_path'], 'rb').read(12)
    ok = h[:3] == b'\xff\xd8\xff' or h[:8] == b'\x89PNG\r\n\x1a\n' or h[:4] == b'RIFF' or h[:4] == b'GIF8' or h[4:8] == b'ftyp'
    if not ok: bad.append(p['image_path'])
print('bad magic', len(bad), bad[:10])
