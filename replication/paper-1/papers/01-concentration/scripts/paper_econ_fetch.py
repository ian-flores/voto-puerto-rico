"""Optional refresh of historical BLS and Census fields."""
from pathlib import Path
import pandas as pd,requests,zipfile,io,json
r=Path('public/research/paper1')
cache=Path('../work/six')
cache.mkdir(parents=True,exist_ok=True)
sources={}
def get(k,url):
 sources[k]=url
 f=cache/k
 if not f.exists():
  res=requests.get(url,timeout=180);res.raise_for_status();f.write_bytes(res.content)
 return f
a=pd.read_csv(get('pep','https://www2.census.gov/programs-surveys/popest/datasets/2000-2010/intercensal/puerto-rico/prm-est00int-agesex-5yr.csv'),encoding='latin1').query('SEX==0 and AGEGRP==0').copy()
a['id']=72000+a.MUNICIPIO
assert len(a)==78
df=[]
for yr in [2003,2007]:
 z=zipfile.ZipFile(get('bls'+str(yr),f'https://data.bls.gov/cew/data/files/{yr}/csv/{yr}_annual_singlefile.zip'))
 with z.open(z.namelist()[0]) as f:
  jobs=pd.read_csv(io.BytesIO(next(f)+b''.join(s for s in f if s.startswith(b'"72'))),encoding='latin1',dtype={'industry_code':str})
 jobs=jobs.query('own_code==0 and industry_code=="10" and disclosure_code.isna()').rename(columns={'area_fips':'id'})
 m=a[['id',f'POPESTIMATE{yr}']].rename(columns={f'POPESTIMATE{yr}':'population'}).merge(jobs[['id','year','annual_avg_emplvl','annual_avg_estabs']],on='id',validate='1:1')
 print(yr,len(m));assert len(m)==78
 df.append(m)
pd.concat(df).to_csv(r/'early-economy.csv',index=False)
(r/'economic-sources.json').write_text(json.dumps(sources,indent=2))
