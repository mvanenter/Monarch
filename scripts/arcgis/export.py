import arcpy as a,os
from PIL import Image
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
p=a.mp.ArcGISProject(os.path.abspath('Monarch.aprx'))
assert not p.listBrokenDataSources()
l=p.listLayouts()[0]
assert (l.pageWidth,l.pageHeight)==(420,594)
frames=l.listElements('MAPFRAME_ELEMENT')
assert len(frames)==4 and len(set(str(f.camera.getExtent()) for f in frames))==1
for f in frames:
 assert f.map.spatialReference.factoryCode==102008
 vals=[int(a.management.GetCount(ly)[0]) for ly in f.map.listLayers() if ly.definitionQuery]
 print(f.name,vals,sum(vals),flush=True)
 assert sum(vals)==dict(Winter=182,Spring=489,Summer=1160,Autumn=1054)[f.name]
 f.exportToPNG(os.path.abspath(f.name+'.png'),resolution=200,transparent_background=False)
l.exportToPNG(os.path.abspath('A2.png'),resolution=300)
print(Image.open('A2.png').size)

