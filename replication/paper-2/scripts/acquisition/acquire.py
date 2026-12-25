"""Additional contests, electoral units and income distributions."""
from history import cache,out,fetch,older,latest
from concurrent.futures import ThreadPoolExecutor
import collections,re,json,sqlite3,zipfile,io
import numpy as np,pandas as pd,shapefile,shapely as s
from shapely.geometry import shape
from bs4 import BeautifulSoup
ep='https://electionspuertorico.org/'
years=[2012,2016,2020,2024]
def units24():
    search='https://www.arcgis.com/sharing/rest/search?q=owner%3Aalsanchez28%20AND%20type%3A%22Feature%20Service%22%20AND%20unidades&num=100'
    links=[i for suffix in ['','101','201'] for i in json.load(open(fetch('unitsarc'+suffix,search+('&start='+suffix if suffix else '')+'&f=json')))['results'] if re.match(r'^\d{3}_Uni_VIEW',i['title'])]
    assert len(set(i['title'] for i in links))==114
    def download(i):
        url=i['url']+'/0/query?where=1%3D1&outFields=*&outSR=4326&f=geojson'
        return json.load(open(fetch('unit-'+i['title']+'.json',url)))['features']
    with ThreadPoolExecutor(4) as pool:
        return [f for group in pool.map(download,links) for f in group]

def read_units(year):
    keys=['PREKEY','UNIKEY']
    if year<2020:
        df=pd.read_excel(fetch(f'units{year}.xls',ep+f'datos/{year}/Unidades.xls')).dropna(subset=keys).set_index(keys)
        assert df.index.is_unique
        df=df.filter(regex='^(COM_|GOB_|ALC_|CON_|EST_|INSCRITOS|VOTARON)')
        checks=pd.read_excel(cache/f's{year}.xls',nrows=110).set_index('PREKEY').sort_index()
        assert (df.groupby(level=0).sum()==checks[df.columns]).all().all()
    else:
        parts=[]
        for table,prefix in [('estatal','GOB_|COM_|EST_|INSCRITOS'),('municipal','ALC_|MUN_'),('plebiscito','PLE_')]:
            f=zipfile.ZipFile(cache/'scr20.zip').open(table+'.csv') if year==2020 else fetch('s24.csv' if table=='estatal' else table+'.csv',ep+'datos/2024/escrutinio/'+table+'.csv')
            a=pd.read_csv(f)
            assert not a.duplicated(keys+['COLKEY']).any()
            grouped=a.groupby(keys)
            part=grouped.sum(numeric_only=True,min_count=1).filter(regex='^('+prefix+')')
            part[table+'_rows']=grouped.size()
            parts.append(part)
        assert all(a.index.equals(parts[0].index) for a in parts)
        df=pd.concat(parts,axis=1)
    df.index=pd.MultiIndex.from_tuples([(f'{int(k):03}',f'{int(j):02}') for k,j in df.index],names=['code','unit'])
    df=df.sort_index()
    df['year']=year
    df['type']=np.where(df.index.get_level_values('unit').astype(int)>=70,'special','ordinary')
    assert df.loc[df.type=='special','INSCRITOS'].sum()==0
    df['participation']=df.VOTARON if year==2012 else df.EST_TOT
    return df.reset_index()

def pleb17():
    page=BeautifulSoup(fetch('ref17',ep+'2017/precintos.php').read_bytes(),'html.parser')
    rows=[[i.get_text(strip=True) for i in r.select('td,th') if i.get_text(strip=True)] for r in page.select('tr')]
    cols=['PLE_EST','PLE_COMBINED','PLE_TERR','PLE_VALID','PLE_BLN','PLE_NUL','PLE_TOT','INSCRITOS']
    def pick(r):return [int(r[i].replace(',','')) for i in [0,2,4,6,7,8,9,10]]
    d=pd.DataFrame([dict(code=r[0],year=2017,**dict(zip(cols,pick(r[2:])))) for r in rows if r and r[0].isdigit()])
    assert len(d)==110 and d[cols].sum().tolist()==pick(rows[-1][1:])
    return d

def geo_units(y):
    if y==2020:
        z=zipfile.ZipFile(cache/'prtv.zip')
        rd=shapefile.Reader(**{k:io.BytesIO(z.read('PR2020TV.'+k)) for k in ['shp','shx','dbf']},encoding='latin1')
        pairs=[(f'{r.record.Precinto:03}{r.record.Unidad:02}',shape(r.shape)) for r in rd.iterShapeRecords()]
    else:
        pairs=[(f"{int(f['properties']['Precinto']):03}{int(f['properties']['Unidad']):02}",shape(f['geometry'])) for f in units24()]
    grouped=collections.defaultdict(list)
    for k,g in pairs:grouped[k].append(s.make_valid(g))
    return {k:s.union_all(v) for k,v in grouped.items()}

def assign(blocks,shapes,ids):
    keys=list(shapes)
    tree=s.STRtree(list(shapes.values()))
    i,j=tree.query(s.points(blocks.x,blocks.y),predicate='within')
    hits=pd.DataFrame({'idx':i,'key':np.array(keys)[j]})
    hits=hits[hits.key.str[:3].map(ids)==blocks.id.values[i]]
    hits=hits[~hits.idx.duplicated(keep=False)]
    return hits.set_index('idx').key.reindex(blocks.index).fillna('')

def income(y,bg):
    fields=['B19001','C17002']
    path=cache/f'income{y}{bg}.pkl'
    if not path.exists():
        d=latest(bg,fields) if y==2023 else older(y,bg,fields)
        d.to_pickle(path)
    d=pd.read_pickle(path)
    assert d.shape[1]==25 and d.notna().all().all() and d.min().min()>=0
    return d
def rates(d):
    def col(i):return d[f'B19001_{i:03}']
    a=pd.DataFrame({'low':sum(col(i) for i in range(2,6)),'middle':sum(col(i) for i in range(6,11)),
      'upper':sum(col(i) for i in range(11,14)),'high':sum(col(i) for i in range(14,18))})
    assert np.allclose(a.sum(axis=1),col(1))
    a=100*a.div(col(1),axis=0)
    a['poverty']=100*(d.C17002_002+d.C17002_003)/d.C17002_001
    a['deep']=100*d.C17002_002/d.C17002_001
    return a
def allocate(d,w,key):
    a=w.join(d,on='bg')
    assert a.B19001_001.notna().all()
    return a[list(d)].mul(a.n,axis=0).groupby(a[key]).sum()
def simplify(g):
    parts=[]
    for part in s.get_parts(g.simplify(.00013)):
        if part.geom_type!='Polygon':continue
        for ring in s.get_rings(part):
            parts.append('M'+' '.join(f'{round((x+68)*100000)},{round((19-y)*105200)}' for x,y in ring.coords)+'Z')
    return ''.join(parts)
def build():
    from boundaries import census
    db=sqlite3.connect(out/'atlas.sqlite')
    names=dict(db.execute('select id,name from municipalities'))
    allunits=[];precincts=[];dem=[];spatial={};unit_income=[];money=[];geo={}
    b=census(False)
    for y in years:
        u=read_units(y)
        panel=pd.read_sql(f'select * from precinct_panel where year={y}',db,index_col='code')
        ids=panel.id.to_dict()
        u['id']=u.code.map(ids)
        u['key']=u.code+u.unit
        u['municipality']=u.id.map(names)
        assert u.id.notna().all()
        a=u.groupby('code').sum(numeric_only=True,min_count=1).drop(columns='year')
        check=pd.read_sql(f'select * from state_ballots where year={y}',db,index_col='code').sort_index()
        for k in a.filter(regex='^(GOB_|COM_|INSCRITOS)').columns:
            assert np.allclose(a[k].fillna(0),check[k].fillna(0)),(k,y)
        assert (a.INSCRITOS>=a.participation).all()
        a['year']=y;a['id']=a.index.map(ids)
        a['abstention_proxy']=a.INSCRITOS-a.participation
        precincts.append(a.reset_index())
        allunits.append(u)
        d=income(y-1,True);m=income(y-1,False)
        w=pd.read_sql('select * from precinct_weights where plan=?',db,params=[2022 if y==2024 else 2011])
        p=allocate(d,w,'code')
        single=panel[panel['mode']=='municipal'].id
        p.loc[single.index]=m.loc[single].values
        for frame,level in [(m,'municipality'),(p,'precinct')]:
            r=rates(frame)
            assert r.notna().all().all()
            dem.append(r.assign(year=y,level=level).reset_index(names='key'))
            money.append(frame.join(r).assign(year=y,level=level).reset_index(names='key'))
        if y>=2020:
            shapes=geo_units(y)
            assert set(shapes)==set(u[u.type=='ordinary'].key)
            geo[y]={k:simplify(g) for k,g in shapes.items()}
            assert all(geo[y].values())
            b[str(y)]=assign(b,shapes,ids)
            blocks=census(True) if y==2020 else b.copy()
            blocks['key']=assign(blocks,shapes,ids) if y==2020 else b[str(y)]
            group=blocks[blocks.key!=''].groupby(['bg','key']).n.sum().reset_index()
            group.n/=group.groupby('bg').n.transform('sum')
            alloc=allocate(d,group,'key')
            r=rates(alloc).replace([np.inf,-np.inf],np.nan)
            money.append(alloc.join(r).assign(year=y,level='unit').reset_index(names='key'))
            unit_income.append(r.assign(year=y).reset_index(names='key'))
            print(y,len(shapes),len(r),r.isna().sum().to_dict(),flush=True)
        print(y,len(u),len(u[u.type=='ordinary']),int(a.participation.sum()),flush=True)
    flow=b.groupby(['id','2020','2024']).n.sum().reset_index()
    flow.columns=['id','unit2020','unit2024','population']
    flow['share2020']=flow.population/flow.groupby(['id','unit2020']).population.transform('sum')
    flow['share2024']=flow.population/flow.groupby(['id','unit2024']).population.transform('sum')
    flow.loc[flow.unit2020=='','share2020']=np.nan
    flow.loc[flow.unit2024=='','share2024']=np.nan
    flow['likely_match']=(flow.share2020>=.98)&(flow.share2024>=.98)
    print('matches',flow.likely_match.sum(),flow[flow.likely_match].population.sum(),flow[(flow.unit2020=='')|(flow.unit2024=='')].population.sum())
    units=pd.concat(allunits,ignore_index=True).merge(pd.concat(unit_income),on=['year','key'],how='left',validate='1:1')
    extra=pleb17();extra['id']=extra.code.map(dict(db.execute('select code,id from precinct_panel where year=2016')))
    pre=pd.concat(precincts+[extra],ignore_index=True)
    pre['municipality']=pre.id.map(names)
    mun=pre.groupby(['year','id','municipality']).sum(numeric_only=True,min_count=1).reset_index()
    pairs=flow[flow.likely_match].copy()
    assert pairs.unit2020.is_unique and pairs.unit2024.is_unique
    for y in (2020,2024):
        sub=units[units.year==y].set_index('key')
        cols=['municipality','INSCRITOS','participation','poverty','low','middle','upper','high']+[k for k in sub if k.startswith(('GOB_','ALC_','COM_')) and sub[k].notna().any()]
        pairs=pairs.join(sub[cols].add_suffix('_'+str(y)),on='unit'+str(y))
    datasets={'unit_pairs':pairs,'unit_results':units,'precinct_results':pre,'municipal_results':mun,'income_distribution':pd.concat(money),'unit_overlap':flow}
    for k,df in datasets.items():
        df.to_sql(k,db,if_exists='replace',index=False)
        df.to_csv(out/(k+'.csv'),index=False,float_format='%.6f')
    # Merge survey fields into the public atlas CSVs without changing the source tables.
    survey=pd.concat(dem)
    for y in years:
        def demo(level):
            return survey[(survey.year==y)&(survey.level==level)].set_index('key').drop(columns=['year','level'])
        municipal=demo('municipality')
        bycode=demo('precinct')
        for table,file,join,lookup in [('municipal_history','municipalities'+('' if y==2024 else '-'+str(y)),'id',municipal),
              ('precinct_panel',f'precincts-{y}','code',bycode),
              ('comparable_panel',f'comparable-{y}','code',pd.concat([municipal,bycode]))]:
            frame=pd.read_sql(f'select * from {table} where year=?',db,params=[y]).dropna(axis=1,how='all')
            enriched=frame.join(lookup.drop(columns=frame.columns.intersection(lookup.columns)),on=join)
            assert enriched.poverty.notna().all() and enriched.low.notna().all()
            enriched.to_csv(out/(file+'.csv'),index=False,float_format='%.6f')
    for t,cols in [('unit_results','year,key'),('unit_pairs','unit2020'),('precinct_results','year,code'),('municipal_results','year,id'),('income_distribution','year,level,key')]:
        db.execute(f'CREATE UNIQUE INDEX {t}_lookup ON {t} ({cols})')
    db.commit()
    db.close()
    def compact(df):
        cols=[c for c in df.columns if not c.startswith(('MUN_','EST_','STATUS_'))]
        return json.dumps(cols)+','+df[cols].to_json(orient='values',double_precision=5)
    (out/'acquired.js').write_text('const matchKeys='+json.dumps(dict(zip(pairs.unit2020,pairs.unit2024)))+';'+'const unpack=(cols,rows)=>rows.map(row=>Object.fromEntries(cols.map((k,i)=>[k,row[i]])));\n'+
        'const unitData=unpack('+compact(units)+'),precData=unpack('+compact(pre)+'),munData=unpack('+compact(mun)+'),incomeData=unpack('+compact(pd.concat(dem))+'),unitShapes='+json.dumps(geo))
if __name__=='__main__':build()
