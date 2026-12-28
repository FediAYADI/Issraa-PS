# -*- coding: utf-8 -*-
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
js = open('js/product-catalogue.js', encoding='utf-8').read()
print('raw É:', 'É' in js)
print('u-esc count:', len(re.findall(r'\\u[0-9a-fA-F]{4}', js)))
m = re.search(r'"name": "([^"]*\\u[0-9a-fA-F]{4}[^"]*)"', js)
print(m.group(1)[:100] if m else 'none')
