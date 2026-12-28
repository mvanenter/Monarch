import os,sys,shapefile as sf,shapely as sh,shapely.ops as ops
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root.parent);sys.path.insert(0,str(root.parent))
from analyse import land,tr,countries
os.chdir(root)
from pyproj import CRS
for name in ['Outline','Divisions']:
 with sf.Writer(name,shapeType=sf.POLYLINE) as w:
  w.field('Nation','C',3)
  def add(g,c):
   g=ops.transform(tr.transform,g).simplify(1300)
   lines=[list(p.coords) for p in sh.get_parts(g) if p.geom_type=='LineString' and p.length>7000]
   if lines:w.line(lines);w.record(c)
  if name=='Outline':
   for c,g in land.items():add(g.boundary,c)
  else:
   for r in sf.Reader('divisions.zip').iterShapeRecords():
    c=countries.get(r.record.ADM0_A3)
    if c:add(sh.intersection(sh.geometry.shape(r.shape.__geo_interface__),land[c]),c)
 Path(name+'.prj').write_text(CRS('ESRI:102008').to_wkt('WKT1_ESRI'))
 print(name,set(r.Nation for r in sf.Reader(name).records()))

