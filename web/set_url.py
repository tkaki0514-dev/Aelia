import sys,re
u=sys.argv[1].rstrip('/')+'/'
s=open('index.html',encoding='utf-8').read().replace('https://tkaki0514-dev.github.io/Aelia/site/',u)
open('index.html','w',encoding='utf-8').write(s)
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>%s</loc><lastmod>2026-12-04</lastmod></url>\n</urlset>\n'%u)
open('robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n'%u)
