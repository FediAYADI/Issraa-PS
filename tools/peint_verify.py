# -*- coding: utf-8 -*-
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BS = chr(92); Q = chr(34)
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"peinture": [')
bstart = js.find('[', start); depth = 0; end = bstart
for i in range(bstart, len(js)):
    if js[i] == '[': depth += 1
    elif js[i] == ']':
        depth -= 1
        if depth == 0: end = i; break
block = js[bstart:end+1]
entries = re.findall(r'"name":\s*"((?:[^"\\]|\\.)*)",\s*\n\s*"image":\s*"((?:[^"\\]|\\.)*)"', block)
print('entries', len(entries), 'imaged', sum(1 for n, i in entries if i))
d = json.load(open('product_catalogue.json', encoding='utf-8'))
outs = [p for p in d if p.get('category') == 'peinture']
def unesc(s):
    return s.replace(BS + Q, Q).replace(BS + BS, BS)
mism = [(i, n, outs[i]['product_name']) for i, (n, im) in enumerate(entries) if unesc(n) != outs[i]['product_name']]
print('name mismatches', len(mism), mism[:5])
imism = [(i, im, outs[i].get('image_path', '')) for i, (n, im) in enumerate(entries) if im != outs[i].get('image_path', '')]
print('img mismatches', len(imism), imism[:5])
bad = []
seen = set()
for p in outs:
    f = p.get('image_path', '')
    if f and f not in seen:
        seen.add(f)
        sig = open(f, 'rb').read(12)
        if not (sig[:3] == b'\xff\xd8\xff' or sig[:8] == b'\x89PNG\r\n\x1a\n' or sig[:4] == b'RIFF' or sig[:4] == b'GIF8'):
            bad.append(f)
print('files', len(seen), 'bad', bad)
