import json,glob,re,shapefile,shapely as sh,pandas as pd,numpy as np
from pyproj import Transformer
from pathlib import Path
def read(f):return json.loads(Path(f).read_bytes())
countries={'CAN':'CA','USA':'US','MEX':'MX'}
land={countries[r.record.ADM0_A3]:sh.make_valid(sh.geometry.shape(r.shape.__geo_interface__)) for r in shapefile.Reader('countries.zip').iterShapeRecords() if r.record.ADM0_A3 in countries}
land['US']=sh.intersection(land['US'],sh.box(-125,24,-66,50))
tr=Transformer.from_crs(4326,'ESRI:102008',always_xy=True)
seasons=['Winter','Spring','Summer','Autumn']
def season(m):return seasons[(m%12)//3]
def records():
 for f in sorted(glob.glob('y20*.json')):
  for r in read(f)['results']:
   g=r.get
   c=g('countryCode');x=g('decimalLongitude');y=g('decimalLatitude');m=g('month');yr=g('year');u=g('coordinateUncertaintyInMeters')
   issues=' '.join(g('issues',[]))
   cap=str(g('http://unknown.org/captive_cultivated','unknown')).lower()
   notes=' '.join(str(g(k,'')) for k in ['establishmentMeans','degreeOfEstablishment','occurrenceRemarks','organismRemarks','habitat','dynamicProperties'])
   lic=g('license','').replace('https:','http:')
   reason='keep'
   if lic not in ['http://creativecommons.org/licenses/by/4.0/legalcode','http://creativecommons.org/publicdomain/zero/1.0/legalcode']:reason='rights'
   elif g('speciesKey')!=5133088 or g('taxonomicStatus')!='ACCEPTED' or 'TAXON_MATCH_' in issues:reason='taxon'
   elif g('occurrenceStatus') not in ['PRESENT','DETECTED'] or g('basisOfRecord') not in ['HUMAN_OBSERVATION','OBSERVATION','MACHINE_OBSERVATION']:reason='evidence'
   elif m not in range(1,13) or yr not in range(2016,2026) or 'RECORDED_DATE_INVALID' in issues:reason='date'
   elif cap in ['true','yes','1'] or re.search('captiv|cultivat|reared|bred in|in captivity|managed',notes,re.I):reason='possible captive'
   elif x is None or y is None or not (-180<=x<=180 and -90<=y<=90) or re.search('COUNTRY_COORDINATE_MISMATCH|COORDINATE_INVALID|ZERO_COORDINATE|COORDINATE_OUT_OF_RANGE|COORDINATE_REPROJECT_FAILED|CONTINENT_COUNTRY_MISMATCH|COUNTRY_INVALID|COORDINATE_UNCERTAINTY_METERS_INVALID|COORDINATE_REPROJECT_SUSPICIOUS',issues):reason='geographic issue'
   elif c not in land or not sh.contains_xy(land[c],x,y):reason='outside mask'
   elif u is not None and not 0<u<=12500:reason='uncertainty'
   yield dict(id=g('key'),source=g('datasetKey'),occ=g('occurrenceID') or None,lic=lic,holder=g('rightsHolder'),taxon=g('acceptedTaxonKey'),country=c,year=yr,month=m,date=g('eventDate'),observer=g('recordedBy'),stage=g('lifeStage') or 'Unknown',status=g('occurrenceStatus'),cap=cap,issues=issues,cluster=g('isInCluster'),lon=x,lat=y,unc=u,result=reason)
def main():
 a=pd.DataFrame(records());assert len(a)==read('sources.json')['count']==a.id.nunique()
 ok=a.result.eq('keep')
 b=a[ok].sort_values('id')
 dup=b.id.duplicated()|(b.occ.notna()&b.occ.duplicated())|(b.observer.notna()&b.date.notna()&b.duplicated(['observer','date','lon','lat','stage']))
 a.loc[b.index[dup],'result']='duplicate'
 a.to_csv('audit.csv',index=False)
 d=a[a.result=='keep'].copy()
 d['season']=d.month.astype(int).map(season);d['winterEnd']=np.where(d.season=='Winter',d.year+(d.month==12),np.nan)
 d['x'],d['y']=tr.transform(d.lon,d.lat)
 d.to_csv('filtered.csv',index=False)
 for k in ['year','month','country','stage','source','lic','cap','taxon','status','cluster']:
  pd.crosstab(d[k],d.season,margins=True).to_csv(k+'.csv')
 pd.crosstab(a.year,a.result,margins=True).to_csv('retention.csv')
 pd.crosstab(d.year,d.month).to_csv('calendar.csv')
 rows=[]
 for size in [25,50,100]:
  d['i']=np.floor(d.x/(size*1000)).astype(int);d['j']=np.floor(d.y/(size*1000)).astype(int)
  grid=d.groupby(['season','i','j']).agg(n=('id','size'),known=('unc','count'),years=('year','nunique'),days=('date',lambda x:x.str[:10].nunique()),sources=('source','nunique')).reset_index()
  grid['per10k']=10000*grid.n/grid.groupby('season').n.transform('sum')
  grid.to_csv(f'grid{size}.csv',index=False)
  for s in seasons:
   z=grid[grid.season==s];n=z.n.sum()
   assert n==(d.season==s).sum() and np.isclose(z.per10k.sum(),10000)
   rows.append([size,s,n,z.known.sum(),len(z),(z.known>0).sum(),(z.n==1).sum(),z.n.max(),round(100*z.n.nlargest(10).sum()/n,2),z.days.sum()])
 pd.DataFrame(rows,columns='km season n knownU cells knownCells singleton peak top10pct cellDates'.split()).to_csv('sensitivity.csv',index=False)
 print(a.result.value_counts(),d.unc.describe(),d.stage.value_counts())
if __name__=='__main__':main()


