from pathlib import Path
import os,json,hashlib,pandas as pd,numpy as np
os.chdir(Path(__file__).resolve().parent.parent)
dest=Path('stage1b')
d=pd.read_csv('filtered.csv',low_memory=False)
c=pd.read_csv('credits.csv')
hashes={f:h for h,f in (l.split() for l in Path('SHA256.txt').read_text().splitlines())}
pages=sorted(Path().glob('y20*.json'))
a={}
for f in pages:
 data=f.read_bytes()
 assert hashlib.sha256(data).hexdigest()==hashes[f.name]
 for r in json.loads(data)['results']:a[r['key']]=(r['datasetKey'],r.get('occurrenceID') or None,r['license'],f.name)
assert len(a)==34627 and len(d)==27960
for r in d.itertuples():
 k,o,lic,f=a[r.id]
 assert k==r.source and (o==r.occ or (not o and pd.isna(r.occ))) and lic==r.lic
assert set(d.lic)=={'http://creativecommons.org/licenses/by/4.0/legalcode','http://creativecommons.org/publicdomain/zero/1.0/legalcode'}
d['archive']=[a[i][3] for i in d.id]
d['GBIF']='https://www.gbif.org/occurrence/'+d.id.astype(str)
i=d.source.str.startswith('50c9509d')
d.loc[i,'iNatID']=d.loc[i,'occ'].str.extract(r'/observations/(\d+)$',expand=False)
assert d.iNatID.nunique()==27880
d['sourceURL']=d.occ.fillna(d.GBIF)
d['credit']=d.holder.fillna(d.observer).fillna(d.source.map(c.set_index('key').dataset))
d['terms']=np.where(d.lic.str.contains('/by/'),'CC BY 4.0','CC0 1.0')
d[['GBIF','sourceURL','iNatID','credit','observer','holder','terms','lic','source','archive']].to_csv(dest/'Attribution.csv',index=False,encoding='utf-8-sig')
s=c[c.kept>0].copy()
s=s.merge(pd.crosstab(d.source,d.terms),left_on='key',right_index=True)
s.to_csv(dest/'Publishers.csv',index=False)
s[['key','datasetDOI','kept']].to_csv(dest/'DOI-contributions.csv',index=False)
g=pd.read_csv('grid50.csv')
n=d.groupby(['season',np.floor(d.x/50000).rename('i'),np.floor(d.y/50000).rename('j')]).size()
assert np.array_equal(n.values,g.set_index(['season','i','j']).n.reindex(n.index).values)
assert np.allclose(g.per10k,10000*g.n/g.groupby('season').n.transform('sum'))
print(len(pages),'pages verified',len(a),len(d),len(g),d.season.value_counts().to_dict())

