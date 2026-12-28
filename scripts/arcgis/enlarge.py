from pathlib import Path
import os,hashlib,arcpy as a
from PIL import Image
os.chdir(Path(__file__).resolve().parent)
def digest(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
files=['Monarch.aprx','Monarch.png','A2.png','Adult.png','Larva.png','Paper.jpg','../grid50.csv']
orig=list(map(digest,files))
dest=Path('Monarch-Enlarged.aprx').resolve()
assert not dest.exists()
p=a.mp.ArcGISProject(os.path.abspath('Monarch.aprx'))
l=p.listLayouts()[0]
def style(f):
 return [(ly.name,ly.definitionQuery,ly.symbology.renderer.symbol.color) for ly in f.map.listLayers()]
before={}
for f in l.listElements('MAPFRAME_ELEMENT'):
 before[f.name]=style(f)
 print(f.name,'original',f.camera.scale,f.camera.getExtent())
 f.camera.scale=40000000
 f.camera.X=260000;f.camera.Y=240000
note=next(t for t in l.listElements('TEXT_ELEMENT') if 'Reports reflect' in t.text)
note.elementPositionY=38
blank=note.clone('_blank')
blank.name='Blank areas'
blank.text=note.text.replace('Reports reflect uneven sampling. They do not measure abundance or trace individual journeys.','Blank areas have no retained records. They do not establish species absence.')
blank.elementPositionY=31
next(t for t in l.listElements('TEXT_ELEMENT') if 'GBIF occurrence' in t.text).elementPositionY=23
p.saveACopy(str(dest))
q=a.mp.ArcGISProject(str(dest))
assert not q.listBrokenDataSources()
l=q.listLayouts()[0]
assert (l.pageWidth,l.pageHeight)==(420,594)
frames=l.listElements('MAPFRAME_ELEMENT')
assert len(frames)==4
for f in frames:
 assert f.map.spatialReference.factoryCode==102008 and f.camera.scale==40000000 and f.camera.heading==0
 assert style(f)==before[f.name]
 e=f.camera.getExtent()
 assert all(abs(a-b)<0.01 for a,b in zip((e.XMin,e.YMin,e.XMax,e.YMax),(-3580000,-3020000,4100000,3500000)))
 n=0;total=0;rate=0
 for ly in f.map.listLayers():
  if not ly.definitionQuery:continue
  with a.da.SearchCursor(ly,['SHAPE@','Records','Per10k']) as cur:
   for g,r,v in cur:
    b=g.extent
    assert e.XMin<b.XMin<b.XMax<e.XMax and e.YMin<b.YMin<b.YMax<e.YMax
    n+=1;total+=r;rate+=v
 assert abs(rate-10000)<0.001 and (n,total)==dict(Winter=(182,1269),Spring=(489,2945),Summer=(1160,13782),Autumn=(1054,9964))[f.name]
 print(f.name,n,total,f.camera.scale,e,flush=True)
for t in l.listElements('TEXT_ELEMENT'):
 if t.elementPositionY<42:print(t.name,t.textSize,t.elementWidth,t.elementHeight,t.elementPositionY)
for t in l.listElements('PICTURE_ELEMENT'):
 print(t.name,t.elementWidth,t.elementHeight)
l.exportToPNG(os.path.abspath('Enlarged.png'),resolution=72)
l.exportToPNG(os.path.abspath('Enlarged-A2.png'),resolution=300)
im=Image.open('Enlarged-A2.png')
assert im.size==(4961,7016) and abs(im.info['dpi'][0]-300)<0.1
assert orig==list(map(digest,files))
print('Passed',im.size,im.info['dpi'])
