from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET, json, csv, collections
web=Path('../website')
class P(HTMLParser):
 def __init__(self):super().__init__();self.title='';self.it=False;self.links=[];self.desc='';self.canonical='';self.alt={};self.structured='';self.ins=False;self.visible=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='title':self.it=True
  if t=='a':self.links.append(a.get('href',''))
  if t=='meta' and a.get('name')=='description':self.desc=a['content']
  if t=='link' and a.get('rel')=='canonical':self.canonical=a['href']
  if t=='link' and a.get('rel')=='alternate':self.alt[a['hreflang']]=a['href']
  if t=='script' and a.get('type')=='application/ld+json':self.ins=True
 def handle_endtag(self,t):
  if t=='title':self.it=False
  if t=='script':self.ins=False
 def handle_data(self,d):
  if self.it:self.title+=d
  elif self.ins:self.structured+=d
  else:self.visible.append(d)
pages={}
for f in web.rglob('index.html'):
 p=P();p.feed(f.read_text());route='/'+str(f.relative_to(web).parent).strip('./')+'/' if f.parent!=web else '/'
 pages[route]=p
assert len(pages)==94
assert len({p.title for p in pages.values()})==94
assert len({p.canonical for p in pages.values()})==94
assert all(p.desc.strip() for p in pages.values())
for route,p in pages.items():
 assert urlsplit(p.canonical).path==route,(route,p.canonical)
 assert set(p.alt)=={'en-GB','uk','x-default'},route
 for key,href in p.alt.items():
  target=pages[urlsplit(href).path]
  assert target.alt==p.alt,(route,key)
 for sub in ['privacy','terms','cookies','review-policy','areas','ukrainian-businesses']:
  assert ('/uk/' if route.startswith('/uk/') else '/')+sub+'/' in p.links,(route,sub)
 graph=json.loads(p.structured)['@graph']
 org=graph[0];assert org['@type']=='Organization' and 'address' not in org and 'telephone' not in org
 assert '7354' not in ''.join(p.visible) and 'mariiamartyniuk1502@gmail.com' not in ''.join(p.visible),route
 if '/areas/' in route and route not in ['/areas/','/uk/areas/']:
  assert any(g.get('@type')=='Service' and g.get('areaServed') for g in graph),route
  assert any(g.get('@type')=='BreadcrumbList' and len(g['itemListElement'])==3 for g in graph),route
 if '/blog/' in route and route not in ['/blog/','/uk/blog/']:
  assert any(g.get('@type')=='BlogPosting' for g in graph),route
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
sitemap=ET.parse(web/'sitemap.xml')
assert {urlsplit(e.text).path for e in sitemap.findall('.//s:loc',ns)}==set(pages)
# crawl via internal links from homepage, ensuring discoverability
visited={'/'};q=collections.deque(['/'])
while q:
 route=q.popleft()
 for link in pages[route].links:
  if link.startswith('/') and not link.startswith('//'):
   path=urlsplit(link).path
   if path in pages and path not in visited:visited.add(path);q.append(path)
assert set(pages)==visited,set(pages)-visited
with open('KEYWORD-MAP.csv',encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==277 and all(r['target_url'] in pages for r in rows)
assert all(not r['monthly_searches'] and r['volume_status']=='Not measured' for r in rows)
print(f'PASS: {len(pages)} pages, unique title/canonical, reciprocal hreflang, crawlable sitemap, policy links, structured data, hidden contacts, {len(rows)} mapped candidate keywords.')
