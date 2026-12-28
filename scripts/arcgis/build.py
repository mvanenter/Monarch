import arcpy as a,os,sys
from pathlib import Path
from PIL import Image
os.chdir(Path(__file__).resolve().parent)
out=sys.argv[1] if len(sys.argv)>1 else 'Monarch'
assert not Path(out+'.aprx').exists()
p=a.mp.ArcGISProject('C:/Program Files/ArcGIS/Pro/Resources/ArcToolBox/Services/routingservices/data/Blank.aprx')
for item in p.listMaps()+p.listLayouts():p.deleteItem(item)
p.defaultGeodatabase=str(Path('../Monarch.gdb').resolve())
p.homeFolder=os.getcwd()
l=p.createLayout(420,594,'MILLIMETER','A continent in four seasons')
P=a.Point
def box(x,y,w,h):return a.Polygon(a.Array([P(x,y),P(x,y+h),P(x+w,y+h),P(x+w,y),P(x,y)]))
def pic(name,x,y,w,ext='.png'):
 f=os.path.abspath(name+ext);u,v=Image.open(f).size
 h=w*v/u
 e=p.createPictureElement(l,box(x,y,w,h),f,name)
 print(name,w,h,u*25.4/w,flush=True)
pic('Paper',-.3,-.4,420.6,'.jpg')
ink='211F1B'
def rgb(hex):return list(bytes.fromhex(hex))
def txt(s,x,y,size,font='Baskerville Old Face',style='Regular',color=ink,width=None,name=None):
 r,g,b=rgb(color)
 e=p.createTextElement(l,P(x,y),'POINT',f"<CLR red='{r}' green='{g}' blue='{b}'>{s}</CLR>",size,font,style,name=name or s[:33])
 e.setAnchor('CENTER_POINT')
 if width:e.textSize*=width/e.elementWidth
 e.elementPositionX=x;e.elementPositionY=y
 return e
def italic(s,x,y,size,**kw):return txt(s,x,y,size,'Palatino Linotype','Italic',**kw)
pic('Adult',227,479,186)
pic('Larva',-1,-1,159)
txt('MONARCH',116,547,101,'Bodoni MT',width=206)
italic('A continent in four seasons',116,518,38,width=180)
italic('Danaus plexippus',116,499,26,color='55422D')
colors=['F1B34F','EC8A2B','D46A25','B54413','81260D']
labels=['< 2','2 – < 5','5 – < 10','10 – < 25','25 +']
def layer(f,q,c,w,n):
 ly=m.addDataFromPath(os.path.abspath(f))
 if q:ly.definitionQuery=q
 ly.name=n
 s=ly.symbology;s.renderer.symbol.color={'RGB':rgb(c)+[100]}
 if w:s.renderer.symbol.size=w
 else:
  s.renderer.symbol.outlineWidth=0
  s.renderer.symbol.outlineColor={'RGB':[0,0,0,0]}
 ly.symbology=s
 return ly
for k,(season,months,count) in enumerate(zip(['Winter','Spring','Summer','Autumn'],['DEC – FEB','MAR – MAY','JUN – AUG','SEP – NOV'],[1269,2945,13782,9964])):
 x=110+200*(k%2);y=297-191*(k//2)
 m=p.createMap(season,'MAP')
 for ly in m.listLayers():m.removeLayer(ly)
 m.spatialReference=a.SpatialReference(102008)
 layer('Divisions.shp',None,'A48A68',.36,'States and provinces')
 layer('Outline.shp',None,'604931',.64,'Coasts and national borders')
 for j,(lo,hi) in enumerate(zip([0,2,5,10,25],[2,5,10,25,10001])):
  layer('../Monarch.gdb/Seasonal50',f"Season = '{season}' AND Per10k >= {lo} AND Per10k < {hi}",colors[j],0,labels[j])
 frame=l.createMapFrame(box(x-96,y,192,163),m,season)
 cim=frame.getDefinition('V3');cim.graphicFrame.borderSymbol=None;cim.graphicFrame.backgroundSymbol=None;frame.setDefinition(cim)
 frame.camera.X=260000;frame.camera.Y=825000;frame.camera.scale=47500000
 txt(season.upper(),x,y+180,35,'Bodoni MT')
 italic(months+'    ·    '+format(count,',')+' records',x,y+168,17)
 print(season,frame.camera.getExtent(),flush=True)
txt('Seasonal observations   ·   2016–2025',276,96,24)
italic('Records per 10,000 in each season, by 50 km square',276,85,17)
for i,c in enumerate(colors):
 x=202+i*38
 txt('■',x-13,74,23,'Arial',color=c,name='Legend swatch '+str(i))
 txt(labels[i].replace('<','&lt;'),x+3,74,15,'Georgia',name='Legend label '+str(i))
italic('Eastern monarchs can fly up to 4,800 km in autumn.',276,58,19)
italic('Their caterpillars feed on milkweed.',276,48,19)
txt('Reports reflect uneven sampling. They do not measure abundance or trace individual journeys.',277,35,13)
txt('GBIF occurrence data   ·   Natural Earth boundaries   ·   AI-assisted illustrations',277,25,13)
txt('MELANIE VAN ENTER  ·  CARTOGRAPHY &amp; DESIGN',277,13,16)
p.saveACopy(os.path.abspath(out+'.aprx'))
l.exportToPNG(os.path.abspath(out+'.png'),resolution=72)


