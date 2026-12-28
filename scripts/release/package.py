import hashlib,os,shutil,zipfile
from pathlib import Path
root=Path('D:/GISProjects/Monarch')
r=root/'release-1.0.0'
os.chdir(r)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for f in ['DOI-contributions.csv','Attribution.csv','Publishers.csv']:shutil.copy(root/'stage1b'/f,r/f)
for pattern in ['*.py','grid*.csv','sensitivity.csv','retention.csv','calendar.csv','SHA256.txt','retrieval.txt','countries.zip','n50.png','per10k25.png','per10k100.png','per10k50.png','Stage1.html']:
 for f in root.glob(pattern):
  Path('studio').mkdir(exist_ok=True);shutil.copy(f,'studio')
for f in (root/'arcgis').iterdir():
 if f.suffix in ['.py','.shp','.dbf','.shx','.prj'] or f.name in ['Monarch-Enlarged.aprx','Monarch.aprx','Adult.png','Larva.png','Paper.jpg','divisions.zip','Enlarged-A2.png']:
  Path('studio/arcgis').mkdir(exist_ok=True);shutil.copy(f,'studio/arcgis')
shutil.copytree(root/'Monarch.gdb','studio/Monarch.gdb',ignore=shutil.ignore_patterns('*.lock'),dirs_exist_ok=True)
for f in ['filtered.csv','audit.csv','grid50.csv','arcgis/Monarch-Enlarged.aprx','arcgis/Enlarged-A2.png']:
 print(f,sha(root/f))
Path('frozen-inputs.sha256').write_text(''.join(sha(root/f)+'  '+f+'\n' for f in ['filtered.csv','audit.csv','grid50.csv','arcgis/Monarch-Enlarged.aprx','arcgis/Enlarged-A2.png']))
items=sorted(f for f in r.rglob('*') if f.is_file() and '.git' not in f.parts and f.name!='checksums.sha256' and f.name!='Monarch-v1.0.0-PRIVATE.zip' and not f.name.endswith('.lock'))
Path('checksums.sha256').write_text(''.join(sha(f)+'  '+f.relative_to(r).as_posix()+'\n' for f in items))
with zipfile.ZipFile('Monarch-v1.0.0-PRIVATE.zip','w',8) as z:
 for f in items+[r/'checksums.sha256']:z.write(f,f.relative_to(r))
with zipfile.ZipFile('Monarch-v1.0.0-PRIVATE.zip') as z:
 assert z.testzip()==None
 for line in z.read('checksums.sha256').decode().splitlines():
  h,n=line.split('  ',1);assert hashlib.sha256(z.read(n)).hexdigest()==h
 print(len(items),'verified')

