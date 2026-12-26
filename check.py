from pathlib import Path
from html.parser import HTMLParser
import json, xml.etree.ElementTree as ET, collections
dist=Path('dist'); pages=list(dist.rglob('index.html'))
class P(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.h1=0;self.canonical=0;self.title=0;self.inld=False;self.ld=[];self.ids=set();self.alt=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='a':self.links.append(a.get('href',''))
  if t=='img':assert 'alt' in a; self.links.append(a['src'])
  if t=='script' and a.get('src'):self.links.append(a['src'])
  if t=='link' and a.get('rel')=='stylesheet':self.links.append(a['href'])
  if t=='link' and a.get('rel')=='canonical':self.canonical+=1
  if t=='link' and a.get('rel')=='alternate':self.alt.append(a.get('hreflang'))
  if t=='h1':self.h1+=1
  if t=='title':self.title+=1
  if t=='script' and a.get('type')=='application/ld+json':self.inld=True
 def handle_data(self,data):
  if self.inld:self.ld.append(data)
 def handle_endtag(self,t):
  if t=='script':self.inld=False
for file in pages:
 p=P();p.feed(file.read_text());assert p.h1==p.canonical==p.title==1,file
 assert set(p.alt)=={'en-GB','uk','x-default'},file
 json.loads(''.join(p.ld))
 for link in p.links:
  if link.startswith('/') and not link.startswith('//'):
   f=dist/link.split('#')[0].strip('/')
   if f.is_dir():f=f/'index.html'
   assert f.exists(),(file,link)
assert len(pages)==94; assert len(ET.parse(dist/'sitemap.xml').getroot())==len(pages)
print(f'PASS: {len(pages)} HTML pages, internal links, H1, metadata, hreflang, valid JSON-LD and sitemap.')
