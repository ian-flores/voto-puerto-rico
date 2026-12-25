"""Optional remote refresh of early unit extracts."""
from pathlib import Path
import pandas as pd,requests,io
o=Path('public/research/paper1')
blocks=[]
for year in [2004,2008]:
 url=f'https://electionspuertorico.org/datos/{year}/Unidades.xls'
 res=requests.get(url,timeout=75);res.raise_for_status()
 a=pd.read_excel(io.BytesIO(res.content)).dropna(subset=['PREKEY','UNIKEY'])
 a=a[['PREKEY','UNIKEY','INSCRITOS']+[k for k in a if k.startswith('GOB_') and k!='GOB_TOT']]
 blocks.append(a.rename(columns={'PREKEY':'code','UNIKEY':'unit'}).assign(year=year))
pd.concat(blocks).fillna(0).astype(int).to_csv(o/'early-units.csv',index=False)
