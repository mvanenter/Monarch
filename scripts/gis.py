import arcpy as a,os,csv
print(a.GetInstallInfo()['Version'],a.ProductInfo())
db=os.path.abspath('Monarch.gdb')
if not a.Exists(db):a.management.CreateFileGDB(os.getcwd(),'Monarch.gdb')
sr=a.SpatialReference(102008)
for km in [25,50,100]:
 fc=os.path.join(db,'Seasonal'+str(km))
 if a.Exists(fc):continue
 a.management.CreateFeatureclass(db,'Seasonal'+str(km),'POLYGON',spatial_reference=sr)
 a.management.AddFields(fc,[['Season','TEXT'],['Records','LONG'],['Per10k','DOUBLE'],['KnownU','LONG'],['YearsN','SHORT']])
 with a.da.InsertCursor(fc,['SHAPE@','Season','Records','Per10k','KnownU','YearsN']) as cur:
  for r in csv.DictReader(open(f'grid{km}.csv')):
   x,y=int(r['i']),int(r['j'])
   poly=a.Polygon(a.Array([a.Point((x+i)*km*1000,(y+j)*km*1000) for i,j in [(0,0),(0,1),(1,1),(1,0),(0,0)]]),sr)
   cur.insertRow([poly,r['season'],int(r['n']),float(r['per10k']),int(r['known']),int(r['years'])])
 print(fc,a.management.GetCount(fc)[0])
