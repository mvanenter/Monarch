import csv,hashlib,ast,shutil,os,json
from pathlib import Path
base=Path('D:/GISProjects/Monarch')
out=base/'release-1.0.0'
os.chdir(out/'repo')
def read(f):
 with open(f,encoding='utf-8-sig',newline='') as h:return list(csv.DictReader(h))
def write(f,rows):
 with open(f,'w',newline='',encoding='utf8') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
d=read(base/'stage1b/Attribution.csv')
assert len(d)==len(set(r['GBIF'] for r in d))==27960
rows=[]
for r in d:
 assert r['terms'] in ('CC BY 4.0','CC0 1.0') and r['credit']
 credit=r['credit']
 if credit[0] in '=+-@':credit="'"+credit
 rows.append(dict(gbifID=r['GBIF'].split('/')[-1],datasetKey=r['source'],contributor=credit,licence=r['terms'],iNaturalistID=r['iNatID']))
write('data/contributors.csv',rows)
pub=[]
for r in read(base/'stage1b/Publishers.csv'):
 assert int(r['kept'])==sum(t['datasetKey']==r['key'] for t in rows)
 pub.append(dict(datasetKey=r['key'],title=r['dataset'],doi=r['datasetDOI'],count=r['kept'],CC0=r['CC0 1.0'],CC_BY=r['CC BY 4.0'],collectionTerms=r['metadataLicense'],citation=ast.literal_eval(r['citation'])['text']))
write('data/publishers.csv',pub)
write('data/monarch.csv',[{k:r[k] for k in ('season','i','j','n','per10k')} for r in read(base/'grid50.csv')])
shutil.copy(out/'Monarch-web.png','Monarch-web.png')
for f in Path('data').glob('*.csv'):
 print(f,f.stat().st_size, f.read_text(encoding='utf8').count('@'))
print([r['citation'][:90] for r in pub])

