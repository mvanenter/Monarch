from pathlib import Path
import arcpy as a,os,hashlib,shutil
from PIL import Image
from pypdf import PdfReader
base=Path('D:/GISProjects/Monarch')
arc=base/'arcgis'
out=base/'release-1.0.0'
os.chdir(out)
p=a.mp.ArcGISProject(str(arc/'Monarch-Enlarged.aprx'))
assert not p.listBrokenDataSources()
l=p.listLayouts()[0]
assert len(l.listElements('MAPFRAME_ELEMENT'))==4
for f in l.listElements('MAPFRAME_ELEMENT'):
 assert f.camera.scale==40000000 and f.map.spatialReference.factoryCode==102008
 e=f.camera.getExtent()
 assert (e.XMin,e.YMin,e.XMax,e.YMax)==(-3580000,-3020000,4100000,3500000)
 n=t=v=0
 for ly in f.map.listLayers():
  if not ly.definitionQuery:continue
  for g,r,w in a.da.SearchCursor(ly,['SHAPE@','Records','Per10k']):
   b=g.extent
   assert e.XMin<b.XMin<b.XMax<e.XMax and e.YMin<b.YMin<b.YMax<e.YMax
   n+=1;t+=r;v+=w
 assert (n,t)==dict(Winter=(182,1269),Spring=(489,2945),Summer=(1160,13782),Autumn=(1054,9964))[f.name] and abs(v-10000)<.001
 print(f.name,n,t)
pdf=out/'Monarch-A2.pdf'
l.exportToPDF(str(pdf),resolution=300,image_quality='BEST',image_compression='DEFLATE',embed_fonts=True,layers_attributes='NONE',georef_info=False,embed_color_profile=True)
l.exportToPNG(str(out/'Monarch-A2.png'),resolution=300)
l.exportToPNG(str(out/'Monarch-web.png'),resolution=96)
im=Image.open('Monarch-A2.png')
print(im.size,im.info['dpi'],Image.open('Monarch-web.png').size)
assert im.size==(4961,7016)
print('approved pixel match',im.tobytes()==Image.open(arc/'Enlarged-A2.png').tobytes())
doc=PdfReader(pdf)
print(len(doc.pages),doc.pages[0].mediabox, list(doc.metadata.keys()))
assert len(doc.pages)==1
for name in ['Monarch-Enlarged.aprx','Adult.png','Larva.png','Paper.jpg']:
 print(name,hashlib.sha256((arc/name).read_bytes()).hexdigest())

