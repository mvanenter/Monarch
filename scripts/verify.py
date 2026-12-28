from analyse import *
import hashlib
assert [season(i) for i in range(1,13)]==['Winter']*2+['Spring']*3+['Summer']*3+['Autumn']*3+['Winter']
a=pd.read_csv('audit.csv',low_memory=False);d=pd.read_csv('filtered.csv',low_memory=False)
assert len(a)==34627 and a.id.is_unique and set(d.id)==set(a.id[a.result=='keep'])
assert d.month.between(1,12).all() and d.year.between(2016,2025).all() and d.unc.dropna().between(0,12500).all()
assert d.occ.dropna().is_unique and not d.lic.str.contains('nc').any()
for k in [25,50,100]:
 g=pd.read_csv(f'grid{k}.csv')
 assert g.n.sum()==len(d) and np.allclose(g.groupby('season').per10k.sum(),10000)
 assert not g.duplicated(['season','i','j']).any()
 if k>25:
  last[['i','j']]=last[['i','j']]//2
  assert last.groupby(['season','i','j']).n.sum().equals(g.set_index(['season','i','j']).n.sort_index())
 last=g
rows=[]
for key,v in a.groupby('source'):
 m=read(key+'.json')
 rows.append([key,m['title'],m.get('doi'),m.get('license'),m.get('citation'),len(v),sum(v.result=='keep')])
pd.DataFrame(rows,columns=['key','dataset','datasetDOI','metadataLicense','citation','raw','kept']).to_csv('credits.csv',index=False)
with open('SHA256.txt','w') as f:
 for p in sorted(Path('.').iterdir()):
  if p.is_file() and p.name!='SHA256.txt':print(hashlib.sha256(p.read_bytes()).hexdigest(),p.name,file=f)
print('Passed')
