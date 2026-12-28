import requests,json,time,datetime,concurrent.futures as cf
from pathlib import Path
def fetch(name,url,p=None):
 f=Path(name)
 if f.exists():return
 for i in range(5):
  try:
   r=requests.get(url,params=p,timeout=90);r.raise_for_status()
   if name.endswith('json'):r.json()
   f.write_bytes(r.content)
   with open('retrieval.txt','a') as log:print(datetime.datetime.now(datetime.timezone.utc),name,r.url,file=log)
   return
  except Exception as e: print(e,flush=True);time.sleep(3+i*4)
 raise RuntimeError(name)
base='https://api.gbif.org/v1/'
url=base+'occurrence/search'
q=dict(taxon_key=5133088,country=['CA','US','MX'],year='2016,2025')
fetch('counts.json',url,dict(q,limit=0,facet=['license','year']))
p=dict(q,license=['CC0_1_0','CC_BY_4_0'],limit=300)
def page(i):fetch('page%05d.json'%i,url,dict(p,offset=i))
page(0)
n=json.load(open('page00000.json',encoding='utf8'))['count'];print(n,flush=True)
assert n<100000
with cf.ThreadPoolExecutor(3) as pool:
 jobs=[pool.submit(page,i) for i in range(300,n,300)]
 fetch('children.json',base+'species/5133088/children?limit=200')
 fetch('match.json',base+'species/match?name=Danaus%20plexippus')
 fetch('countries.zip','https://naturalearth.s3.amazonaws.com/50m_cultural/ne_50m_admin_0_countries_lakes.zip')
 fetch('terms.html','https://www.naturalearthdata.com/about/terms-of-use/')
 for j in jobs:j.result()
