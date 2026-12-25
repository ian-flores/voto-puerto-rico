"""From repo root after make build with acquisition cache. Freeze all candidate links >=.8."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path('build').resolve()))
import history
if len(sys.argv)>1:history.cache=Path(sys.argv[1])
from history import fetch,cache,out
from acquire import assign,geo_units,simplify,income,rates,allocate
from boundaries import census,weights,demographics
from shapely.geometry import shape,mapping

import shapely as s,pandas as pd,numpy as np,pyproj,sqlite3,zipfile,json,io,shapefile
root=out/'research'
source=fetch('mg.zip','https://raw.githubusercontent.com/mggg-states/PR-shapefiles/0f5051f03722d99b99739f2d9b5d96a9acbdbe42/PR.zip')
mg=zipfile.ZipFile(source)
project=pyproj.Transformer.from_crs(pyproj.CRS.from_wkt(mg.read('PR.prj').decode()),4326,always_xy=True).transform
prec={};mgids={}
for r in shapefile.Reader(str(source)).iterShapeRecords():
    k=f'{r.record.Code:03}'
    mgids[k]=str(72000+r.record.MUNIFP)
    prec[k]=s.make_valid(s.transform(shape(r.shape),project,interleaved=False))
assert len(prec)==110
def polygons(g):
    return s.union_all([p for p in s.get_parts(s.make_valid(g)) if p.geom_type in ('Polygon','MultiPolygon')])
vtd={(f['properties']['geoid'],f['properties']['key']):polygons(shape(f['geometry'])) for f in json.loads(zipfile.ZipFile(root/'census-2010.zip').read('puerto-rico-vtd-2010.geojson'))['features']}
audit=pd.read_csv(root/'historical-screen.csv',dtype={'geoid':str,'key':str,'paired_2024':str}).fillna({'paired_2024':''})
d=pd.read_csv(out/'unit_results.csv',dtype={'id':str,'key':str,'unit':str,'code':str}).query("type=='ordinary'")
assert not d.duplicated(['year','key']).any()
u=d.set_index(['year','key'])
candidate=audit[audit.passes_screen]
later=geo_units(2020)
new=geo_units(2024)
def assign_points(frame,geoms):
    t=s.STRtree(list(geoms.values()))
    idx,j=t.query(s.points(frame.x,frame.y),predicate='within')
    hits=pd.DataFrame({'idx':idx,'id':np.array(list(geoms))[j,0],'key':np.array(list(geoms))[j,1]})
    hits=hits[hits.id==frame.id.values[idx]]
    return hits[~hits.idx.duplicated(False)].set_index('idx').key.reindex(frame.index).fillna('')
b20=census(False)
b20['vtd']=assign_points(b20,vtd)
for y,sh in [(2020,later),(2024,new)]:
    ids={r.code:r.id for r in d[d.year==y].itertuples()}
    b20[str(y)]=assign(b20,sh,ids)
def flows(yr):
    z=b20.groupby(['id','vtd',str(yr)]).n.sum()
    return z,z.groupby(level=[0,1]).sum(),z.groupby(level=[0,2]).sum()
f20,f24=flows(2020),flows(2024)
def matched(mid,k,j,flows):
    z,x,y=flows
    return z.get((mid,k,j),0)/max(x.get((mid,k),0),y.get((mid,j),0),1)
flow=pd.read_csv(out/'unit_overlap.csv',dtype={'id':str,'unit2020':str,'unit2024':str})
flow['edge']=flow.population/np.maximum(*[flow.groupby(['id',j]).population.transform('sum') for j in ('unit2020','unit2024')])
proj=pyproj.Transformer.from_crs(4326,32161,always_xy=True).transform
def project_local(g):return s.transform(g,proj,interleaved=False)
def iou(g,h):return g.intersection(h).area/g.union(h).area
rows=[]
for a in flow.dropna(subset=['unit2020','unit2024']).query('edge>=.8').itertuples():
    mid,k,j=a.id,a.unit2020,a.unit2024
    if (mid,k) not in vtd or k[:3] not in prec:continue
    g=vtd[mid,k];h=polygons(new[j])
    gp,hp,cp,lp=map(project_local,[g,h,prec[k[:3]],polygons(later[k])])
    rows.append(dict(id=mid,key=k,end=j,edge=a.edge,pop=matched(mid,k,j,f24),area=iou(g,h),
      local_area=iou(gp,hp),local_first=iou(gp,lp),local_inside=gp.intersection(cp).area/gp.area))
pd.DataFrame(rows).to_csv('papers/02-selection/inputs/edges.csv',index=False)
