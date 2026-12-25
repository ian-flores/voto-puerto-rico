"""Optional rebuild of the two-vintage Census comparison. Supply a cache directory."""
import re, sys, time, zipfile, hashlib
from pathlib import Path
import pandas as pd
import shapely as s
import shapefile, requests
from shapely.geometry import shape
cache=Path(sys.argv[1])
cache.mkdir(exist_ok=True,parents=True)
sources=[]
def fetch(name,url):
    file=cache/name
    if not file.exists():
        time.sleep(2)
        response=requests.get(url,timeout=90)
        response.raise_for_status()
        file.write_bytes(response.content)
    sources.append((url,hashlib.sha256(file.read_bytes()).hexdigest()))
    return file
def parse(code):
    if not re.fullmatch(r'\d+-\d+',code):return -1
    i,j=map(int,code.split('-'))
    return i*100+j
def shapes(mid,year):
    name=f'tl_2010_{mid}_vtd{year%100:02}.zip'
    file=fetch(name,f'https://www2.census.gov/geo/tiger/TIGER2010/VTD/{year}/{name}')
    out={}
    for r in shapefile.Reader(str(file),encoding='latin1').iterShapeRecords():
        key=parse(r.record[2])
        if key<0:continue
        assert key not in out
        out[key]=(s.make_valid(shape(r.shape)),r.record[4])
    return out
file=fetch('pl10','https://www2.census.gov/census_2010/01-Redistricting_File--PL_94-171/Puerto_Rico/pr2010.pl.zip')
with zipfile.ZipFile(file) as z:
    blocks=pd.DataFrame([(int(l[27:32]),parse(l[161:167].strip()),float(l[347:359]),float(l[336:347]),int(l[318:327]))
        for l in (a.decode('latin1') for a in z.open('prgeo2010.pl')) if l[8:11]=='750' and int(l[318:327])],columns=['id','key','x','y','n'])
assert blocks.n.sum()==3725789
# Freeze the third-party endpoint geometry so the comparison survives service changes.
with zipfile.ZipFile('inputs/endpoints.zip') as endpoints:
    latest={name[:5]:s.from_wkb(endpoints.read(name)) for name in endpoints.namelist()}
links=pd.read_csv('../../data/research/selection/units.csv').query('matched and year==2024').set_index(['id','reference']).key.to_dict()
rows=[]
for mid,b in blocks.groupby('id'):
    old,new=shapes(mid,2000),shapes(mid,2010)
    pts=s.points(b.x,b.y)
    for k,(h,flag10) in new.items():
        if not old:continue
        def score(j):
            g=old[j][0]
            if not g.intersects(h):return 0
            return g.intersection(h).area/g.union(h).area
        j=max(old,key=score)
        g,flag=old[j]
        a=s.contains(g,pts)
        c=b.key==k
        n0=b.n[a].sum()
        n1=b.n[c].sum()
        both=b.n[a&c].sum()
        same=score(k) if k in old else None
        direct=pop=None
        if (mid,k) in links:
            v=latest[f'{links[mid,k]:05d}']
            direct=g.intersection(v).area/g.union(v).area
            i=s.contains(v,pts)
            pop=b.n[a&i].sum()/max(n0,b.n[i].sum(),1)
        rows.append([mid,k,j,flag,flag10,n0,n1,both,score(j),both/max(n0,n1,1),same,direct,pop])
pd.DataFrame(rows,columns=['id','key','oldkey','flag00','flag10','in00','in10','shared','iou','overlap','same_iou','direct_iou','direct_pop']).to_csv('inputs/bridge.csv',index=False,float_format='%.10f')
pd.DataFrame(sources,columns=['url','sha256']).to_csv('inputs/sources.csv',index=False)
