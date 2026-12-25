"""Run via build.py or separately after the 2024 build."""
import csv,io,json,re,sqlite3,subprocess,zipfile
from pathlib import Path
import pandas as pd
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parent
out=root/'public'
cache=root.parent/'work'
base='https://www2.census.gov/programs-surveys/acs/summary_file/'
def fetch(name,url):
    path=cache/name
    if not path.exists():
        subprocess.run(['curl','-fsSL','--retry','3',url,'-o',str(path)+'.tmp'],check=True)
        Path(str(path)+'.tmp').replace(path)
    return path

parties={2012:'PNP PPD PIP MUS PPR PPT',2016:'PPD PNP PIP PPT CID LUG',2020:'PNP PPD PIP MVC PD MOL'}
def returns(year):
    url=f'https://electionspuertorico.org/{year}/gobernador.php'
    html=BeautifulSoup(fetch(f'ep{year}',url).read_bytes(),'html.parser')
    cols=parties[year].split()+['other']
    def counts(row):
        return [int(row[i].replace(',','')) for i in [0,2,4,6,8,10,12 if year==2012 else 13]]
    records=[]
    for tr in html.select('tr'):
        r=[c.get_text(strip=True) for c in tr.select('td,th')]
        if r and r[0].isdigit():
            records.append(dict(year=year,code=r[0],name=r[1],**dict(zip(cols,counts(r[2:])))))
    frame=pd.DataFrame(records)
    assert len(frame)==frame.code.nunique()==110
    assert frame[cols].sum().tolist()==counts(r[1:]),year
    frame['valid']=frame[cols].sum(axis=1)
    frame['source']=url
    return frame

tables='B15003 B15002 B19013 B01002 B17001 B23025 B25003 B25002 B19083 B01001 B19301 B25064 B25077 B11001'.split()
def older(y,bg=False,fields=tables):
    url=base+f'{y}/data/'
    data=zipfile.ZipFile(fetch(f'bg{y}.zip',url+'5_year_by_state/PuertoRico_Tracts_Block_Groups_Only.zip') if bg else fetch(f'pr{y}.zip',url+'5_year_by_state/PuertoRico_All_Geographies_Not_Tracts_Block_Groups.zip'))
    templates=zipfile.ZipFile(fetch(f'tpl{y}.zip',url+f'{y}_5yr_Summary_FileTemplates.zip'))
    ids={r[4]:r[9]+r[10]+(r[13]+r[14] if bg else '') for r in csv.reader(io.TextIOWrapper(data.open(f'g{y}5pr.csv'),encoding='latin1')) if r[2]==('150' if bg else '050')}
    assert len(ids)>2000 if bg else len(ids)==78
    result=[]
    for f in templates.namelist():
        if not f.lower().startswith('seq'):continue
        headers=pd.read_excel(io.BytesIO(templates.read(f)),nrows=0).columns
        keep=[c for c in headers if c.split('_')[0] in fields]
        if not keep:continue
        seq=int(re.search(r'\d+',f)[0])
        rows=[r for r in csv.reader(io.TextIOWrapper(data.open(f'e{y}5pr{seq:04}000.txt'),encoding='latin1')) if r[5] in ids]
        result.append(pd.DataFrame(rows,columns=headers,index=[ids[r[5]] for r in rows])[keep].apply(pd.to_numeric,errors='coerce'))
    return pd.concat(result,axis=1)
def latest(bg=False,fields=tables):
    result=[]
    for code in set(fields)-{'B15002'}:
        name=code.lower()
        path=fetch('education' if code=='B15003' else name,base+'2023/table-based-SF/data/5YRData/acsdt5y2023-'+name+'.dat')
        with path.open() as file:
            rows=[l.strip().split('|') for l in file if l.startswith('1500000US72' if bg else '0500000US72')]
        data=pd.DataFrame([r[1::2] for r in rows],index=[r[0][9:] for r in rows])
        data.columns=[code+f'_{i+1:03}' for i in data.columns]
        result.append(data.apply(pd.to_numeric,errors='coerce'))
    return pd.concat(result,axis=1)
def indicators(y):
    d=latest() if y==2023 else older(y)
    def col(k,i=1):return d[f'B{k}_{i:03}']
    def pct(k,n,den=1):return 100*col(k,n)/col(k,den)
    a=pd.DataFrame(dict(education=sum(pct(15002,i) for i in [15,16,17,18,32,33,34,35]) if 'B15003_022' not in d else 100*sum(col(15003,i) for i in range(22,26))/col(15003),
        income=col(19013),age=col('01002'),poverty=pct(17001,2),unemployment=pct(23025,5,3),
        labor=pct(23025,2),owners=pct(25003,2),vacancy=pct(25002,3),gini=col(19083),
        seniors=sum(pct('01001',i) for i in [20,21,22,23,24,25,44,45,46,47,48,49]),
        youth=sum(pct('01001',i) for i in [3,4,5,6,27,28,29,30]),
        percapita=col(19301),rent=col(25064),value=col(25077),alone=pct(11001,8)))
    print(y,a.min().round(2).to_dict(),a.columns[a.isna().any()].tolist(),flush=True)
    return a
def build():
    db=sqlite3.connect(out/'atlas.sqlite')
    m=pd.read_sql('select * from municipalities',db,index_col='id')
    series={};raw=[]
    for year in [2012,2016,2020,2024]:
        demo=indicators(year-1)
        if year==2024:
            f=m[['name','source','valid','PIP','PNP','PPD','PD','MVC','write_in','density']].join(demo)
        else:
            pr=returns(year)
            raw.append(pr)
            sums=pr.drop(columns=['code','source','year']).groupby('name').sum()
            assert set(sums.index)==set(m.name)
            f=m[['name']].join(sums,on='name').join(demo)
            f['source']=pr.source.iloc[0]
        f['year']=year
        f['survey_end']=year-1
        series[year]=f.reset_index()
    for y,f in series.items():
        assert not f.isna().any().any() and (f.select_dtypes('number')>=0).all().all()
        f.to_csv(out/('municipalities.csv' if y==2024 else f'municipalities-{y}.csv'),index=False,float_format='%.6f')
    series[2024].to_sql('municipalities',db,index=False,if_exists='replace')
    pd.concat(series.values()).to_sql('municipal_history',db,index=False,if_exists='replace')
    pd.concat(raw).to_sql('historical_precincts',db,index=False,if_exists='replace')
    db.close()
    (out/'history.js').write_text('const elections='+json.dumps({y:json.loads(f.to_json(orient='records')) for y,f in series.items()},ensure_ascii=False))
if __name__=='__main__':build()
