"""Optional refresh of historical comparison files from Elecciones en Puerto Rico."""
from bs4 import BeautifulSoup
from pathlib import Path
import requests,pandas as pd,re
p=Path('public/research/paper1')
d=[]
for year,cols in [(2004,['PPD','PNP','PIP','otros']),(2008,['PPD','PNP','PIP','PPR','otros'])]:
 u=f'https://electionspuertorico.org/{year}/gobernador.php'
 resp=requests.get(u,timeout=45);resp.raise_for_status()
 t=BeautifulSoup(resp.content,'html.parser')
 rows=[[c.get_text(' ',strip=True) for c in tr.find_all(['td','th'],recursive=False)] for tr in t.select('tr')]
 def counts(r):return [int(i.replace(',','')) for i in r[:len(cols)*2:2]]
 x=pd.DataFrame([[int(r[0]),r[1],*counts(r[2:])] for r in rows if r and re.fullmatch('[0-9]{3}',r[0])],columns=['code','name']+cols)
 assert x.code.nunique()==len(x)==110 and x.name.nunique()==78
 assert x[cols].sum().tolist()==counts(next(r for r in rows if r and r[0]=='Total, Puerto Rico')[1:])
 d.append(x.assign(year=year,source=u))
pd.concat(d).fillna(0).to_csv(p/'baseline-precincts.csv',index=False)
