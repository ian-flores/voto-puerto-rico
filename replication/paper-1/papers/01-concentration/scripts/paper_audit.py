from pathlib import Path
import pandas as pd,numpy as np,zipfile,shapefile,json,requests
from shapely.geometry import shape,mapping
r=Path('public/research'); out=r/'paper1'; cache=Path('../work')
cache.mkdir(exist_ok=True,parents=True)
def fetch(k,url):
 f=cache/k
 if not f.exists():
  a=requests.get(url,timeout=90);a.raise_for_status();f.write_bytes(a.content)
 return f
geo=fetch('counties20.zip','https://www2.census.gov/geo/tiger/GENZ2020/shp/cb_2020_us_county_500k.zip')
(out/'map.json').write_text(json.dumps({a.record.GEOID:mapping(shape(a.shape).simplify(.001)) for a in shapefile.Reader(str(geo)).iterShapeRecords() if a.record.STATEFP=='72'}))
result=[]
for y in [2012,2016,2020,2024]:
 base=f'https://electionspuertorico.org/datos/{y}/'
 if y<2020:a=pd.read_excel(fetch(f's{y}.xls',base+'Precintos.xls'),nrows=110)
 elif y==2020:a=pd.read_csv(zipfile.ZipFile(fetch('scr20.zip',base+'escrutinio/Colegios.zip')).open('estatal.csv'))
 else:a=pd.read_csv(fetch('s24.csv',base+'escrutinio/estatal.csv'))
 a=a.groupby('PREKEY').sum(numeric_only=True).filter(regex='^GOB_').drop(columns=['GOB_BLN','GOB_NUL','GOB_MVT','GOB_NVT'],errors='ignore')
 cross=pd.read_csv(f'public/precincts-{y}.csv').set_index('code')
 assert set(a.index)==set(cross.index)
 result.append(pd.DataFrame(dict(year=y,id=cross.id,PNP=a.GOB_PNP,PPD=a.GOB_PPD,PIP=a.GOB_PIP,valid=a.sum(axis=1),residual=a.GOB_OTR)).rename_axis('code').reset_index())
pd.concat(result).to_csv(out/'audit.csv',index=False)
