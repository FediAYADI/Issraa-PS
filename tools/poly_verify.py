# -*- coding: utf-8 -*-
import json, re, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
CAT, NEXT = 'polyestere', 'pvc'
prods = json.load(open('product_catalogue.json', encoding='utf-8'))
pe = [p for p in prods if p.get('category') == CAT]
js = open('js/product-catalogue.js', encoding='utf-8').read()
start = js.find('"' + CAT + '"'); end = js.find('"' + NEXT + '"', start)
seg = js[start:end]

def unesc(s):
    return s.replace('\\"', '"').replace("\\'", "'").replace('\\\\', '\\')

entries = {}
for m in re.finditer(r'"name": "((?:[^"\\]|\\.)*)",\s*\n\s*"image": "([^"]*)"', seg):
    entries[unesc(m.group(1))] = m.group(2)
mis = []
for p in pe:
    want = p.get('image') or ''
    got = entries.get(p['product_name'])
    if got is None: mis.append(('NOENTRY', p['product_name']))
    elif got != want: mis.append(('DIFF', p['product_name'], got, want))
print('js entries', len(entries), 'json', len(pe), 'mismatches', len(mis))
for x in mis[:10]: print(' ', x)
miss = [p['image_path'] for p in pe if p.get('image_path') and not os.path.exists(p['image_path'])]
print('missing files', len(miss), miss[:5])
bad = []
for p in pe:
    f = p.get('image_path')
    if f and os.path.exists(f):
        d = open(f, 'rb').read(12)
        ok = (d[:3] == b'\xff\xd8\xff' or d[:8] == b'\x89PNG\r\n\x1a\n' or d[:4] == b'RIFF'
              or d[:6] in (b'GIF87a', b'GIF89a') or d[8:12] == b'WEBP' or d[:2] == b'BM')
        if not ok: bad.append(f)
print('bad magic', len(bad), bad[:5])
print('imaged', sum(1 for p in pe if p.get('image_path')), '/', len(pe))
