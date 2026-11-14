# -*- coding: utf-8 -*-
import json,re,sys,requests,time,os
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
s=requests.Session(); s.headers['User-Agent']='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120'
# 1. sitemap
r=s.get('https://www.technoquip-tn.com/sitemap.xml',timeout=60)
urls=re.findall(r'<loc>(https://www\.technoquip-tn\.com/shop/[^<]+)</loc>',r.text)
print('shop urls',len(urls))
json.dump(urls,open('tq_urls.json','w'))
# quick test: fetch one page, find image
test=urls[50]
pg=s.get(test,timeout=30)
print('test',test,pg.status_code)
for pat in [r'property="og:image"\s+content="([^"]+)"',r'itemprop="image"[^>]+src="([^"]+)"',r'"image":\s*"([^"]+)"']:
    m=re.search(pat,pg.text)
    if m: print('IMG',m.group(1)[:120]); break
