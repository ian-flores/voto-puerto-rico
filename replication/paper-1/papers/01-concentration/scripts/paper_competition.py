"""Compare candidate concentration to fixed-party support."""
import pandas as pd,numpy as np
from pathlib import Path
r=Path('public/research');o=r/'paper1'
slates={2004:'PNP PPD PIP',2008:'PNP PPD PIP PPR',2012:'PNP PPD PIP MUS PPR PPT',2016:'PNP PPD PIP PPT CID LUG',2020:'PNP PPD PIP MVC PD MOL',2024:'PNP PPD PIP MVC PD'}
out=[]
for y,keys in slates.items():
 d=pd.read_csv((o if y<2012 else r.parent)/f'precincts-{y}.csv').groupby('id')[keys.split()+['valid']].sum()
 d.loc[0]=d.sum()
 v=d.pop('valid')
 x=d.div(v,axis=0)
 top=x.apply(lambda t:t.nlargest(2).sum(),axis=1)
 assert (x.apply(lambda t:t.nlargest(3).iloc[1]>t.nlargest(3).iloc[2],axis=1)).all()
 c=x.div(x.sum(axis=1),axis=0)
 f=x.copy()
 if y>=2020:f['PIP']+=f.pop('MVC')
 grouped=f.apply(lambda t:t.nlargest(2).sum(),axis=1)
 enc_grouped=1/f.div(f.sum(axis=1),axis=0).pow(2).sum(axis=1)
 out.append(pd.DataFrame(dict(grouped=100*grouped,enc_grouped=enc_grouped,named_top=100*top/x.sum(axis=1),year=y,valid=v,old=100*(x.PNP+x.PPD),leaders=100*top,enc=1/c.pow(2).sum(axis=1),first=x.idxmax(axis=1),second=x.apply(lambda t:t.nlargest(2).index[1],axis=1),pnppip=100*(x.PNP+x.PIP),pip_over_ppd=x.PIP>x.PPD)))
a=pd.concat(out).rename_axis('id').reset_index()
a.to_csv(o/'competition.csv',index=False)
print(a[a.id==0].round(3).to_string(index=False))
a=a[a.id!=0]
print(a.groupby('year').agg({'old':['min','median','max','std'],'pip_over_ppd':'sum'}).round(2))
print(a.groupby(['year','first','second']).size())
b=a.pivot(index='id',columns='year')
q=b['old'][2024]-b['old'][2020]
for k in ['leaders','enc','old','grouped','enc_grouped','named_top']:
 z=b[k][2024]-b[k][2020]
 print(k,(z>0).sum(),z.mean(),pd.crosstab(z>0,q>0))
print('gain share',b.valid.loc[q>0,2024].sum()/b.valid[2024].sum())
print('both loss',((b.old[2024]<b.old[2020])&(b.leaders[2024]>b.leaders[2020])&(b.enc[2024]<b.enc[2020])).sum())
flags=pd.DataFrame(index=b.index)
flags['fixed_change']=q
for k in ['leaders','enc','grouped','enc_grouped','named_top']:
 flags[k+'_change']=b[k][2024]-b[k][2020]
flags['opposite']=(q<0)&(flags.leaders_change>0)
flags['weight']=b.valid[2024]/b.valid[2024].sum()
flags['name']=pd.read_csv(o/'components.csv',index_col='id').name
flags.to_csv(o/'divergence.csv')
b.old.corr(method='spearman').to_csv(o/'rank.csv')
print(flags[flags.opposite].weight.sum(),(b.valid[2024][b.pip_over_ppd[2024]].sum()/b.valid[2024].sum()))
print(flags.sort_values('leaders_change').iloc[[0,-1]].T)
print(flags[flags.opposite].sort_values('fixed_change').head(3).T)
print(pd.crosstab(flags.grouped_change>0,flags.leaders_change>0))
print(pd.crosstab(flags.opposite,flags.enc_change<0))
print(pd.crosstab(flags.opposite,flags.pip_over_ppd if 'pip_over_ppd' in flags else b.pip_over_ppd[2024]))
print(((flags.fixed_change< -1)&(flags.leaders_change>1)).sum())
print('named opposite',((pd.read_csv(o/'components.csv',index_col='id').named_change<0)&(flags.named_top_change>0)).sum())
years=[2004,2008,2012,2016,2020,2024]
features=[]
for y in years:
 h=b.old[y];v=b.valid[y]
 features.append(dict(year=y,sd=h.std(),range=h.max()-h.min(),mean=h.mean(),median=h.median(),mean_local_leaders=np.average(b.leaders[y],weights=v),enc_mean=b.enc[y].mean(),inc_enc=(b.enc[y]>b.enc[y-4]).sum() if y!=2004 else None))
pd.DataFrame(features).to_csv(o/'summary.csv',index=False)
assert flags.opposite.sum()==29 and ((flags.grouped_change>0)==(flags.leaders_change>0)).all()
assert np.all(b.leaders.loc[:,years[:-1]].round(8)==b.old.loc[:,years[:-1]].round(8))
assert flags.loc[flags.opposite,'enc_change'].lt(0).all()
edges=pd.read_csv(r/'neighbors.csv')
i,j=[flags.index.get_indexer(edges[k]) for k in ['id','neighbor']]
assert min(i.min(),j.min())>=0
rng=np.random.default_rng(507)
perms=np.vstack([np.arange(78)]+[rng.permutation(78) for _ in range(9999)])
result=[]
for name in ['fixed_change','leaders_change','opposite','enc_change','grouped_change']:
 z=flags[name].to_numpy(float)[perms]
 z-=z.mean(axis=1,keepdims=True)
 I=78/len(i)*(z[:,i]*z[:,j]).sum(axis=1)/(z*z).sum(axis=1)
 result.append(dict(key=name,I=I[0],p=(I>=I[0]).mean()))
pd.DataFrame(result).to_csv(o/'spatial.csv',index=False)

# Comparisons on named options. Independent candidates have separate identifiers.
from scipy.stats import fisher_exact
cee=pd.read_csv(o/'cee-municipal.csv')
prev=None
rows=[]
for y,slate in slates.items():
    t=pd.read_csv((o if y<2012 else r.parent)/f'precincts-{y}.csv').groupby('id')[slate.split()].sum()
    if y in [2016,2020]:
        official=cee[cee.year==y].set_index('id').cee_named.dropna()
        assert (t.sum(axis=1).loc[official.index]==official).all()
        assert len(official)==(78 if y==2016 else 77)
    if y==2020:
        # Keep the unprinted municipality out of both transcriptions.
        printed=pd.read_csv(o/'cee-candidates-2020.csv').set_index('id')
        assert printed.index.is_unique and set(printed.index)==set(official.index)
        assert printed.page.value_counts().to_dict()=={109:41,110:36}
        assert set(t.index)-set(printed.index)=={72081}
        cols=['PNP','PPD','PIP','named']
        island=pd.read_csv(o/'cee-retrospective.csv').set_index('year').loc[y,cols].astype(int)
        audit=printed.assign(named=official.astype(int),source='printed').astype({"page":"Int64"})
        residual=island-audit[cols].sum()
        audit.loc[72081]={"name":"Lares","page":pd.NA,"source":"by subtraction",**residual.to_dict()}
        audit=audit.sort_index()
        audit.page=audit.page.astype('Int64')
        expected=t.assign(named=t.sum(axis=1)).loc[audit.index,cols]
        np.testing.assert_array_equal(audit[cols],expected)
        audit.to_csv(o/'reconciliation-2020.csv')
    national=t.sum()/t.values.sum()
    local=t.div(t.sum(axis=1),axis=0)
    en=1/(national**2).sum()
    mean=np.average(1/(local**2).sum(axis=1),weights=t.sum(axis=1))
    def nationalization(x):
        d=x.values
        return 1-np.abs(d[:,None]-d).mean()/(2*d.mean())
    ranks=national.sort_values(ascending=False)
    row=dict(year=y,sf=ranks.iloc[2]/ranks.iloc[1],inflation=100*(en-mean)/en,nationalization=national@local.apply(nationalization))
    if prev is not None:
        change=100*abs(national.subtract(prev,fill_value=0))/2
        keep=prev.index.intersection(national.index)
        row.update(type_a=change.drop(keep).sum(),type_b=change[keep].sum())
    prev=national
    rows.append(row)
pd.DataFrame(rows).to_csv(o/'comparisons.csv',index=False)
displaced=b.leaders[2024]-b.old[2024]>.000001
decline=flags.fixed_change<0
assert (abs(b.leaders[2020]-b.old[2020])<1e-9).all()
assert (flags.opposite==(decline & (b.leaders[2024]-b.old[2024]>-flags.fixed_change))).all()
ct=pd.crosstab(displaced,decline)
print(ct,100*flags.weight[displaced].sum(),fisher_exact(ct))
coverage=[]
for t in np.arange(201)/100:
    ok=(flags.fixed_change< -t)&(flags.leaders_change>t)
    coverage.append(dict(threshold=t,n=ok.sum(),votes=100*flags.weight[ok].sum()))
pd.DataFrame(coverage).to_csv(o/'coverage.csv',index=False)
z=pd.read_csv(o/'six-streams.csv').query("stream=='ordinary'").pivot(index='id',columns='year',values='H')
print('2016–20 ordinary',sum(z[2020]<z[2016]),'2016 PNP places',sum(a.query("id!=0 and year==2016")['first']=='PNP'))

# 2012 CGI municipal publication and the precinct files share a publisher.
# Keep this audit separate from CEE transcriptions and compare by name.
published=pd.read_csv(o/'published-2012.csv').set_index('name')
municipal=pd.read_csv(o/'six-returns.csv').query('year==2012').set_index('name')
assert len(published)==78 and published.index.is_unique and set(published.index)==set(municipal.index)
cols=slates[2012].split()
precinct=pd.read_csv(r.parent/'precincts-2012.csv').groupby('id')[cols+['other','valid']].sum()
check=municipal[['id']].join(precinct,on='id',validate='one_to_one')
published['valid']=published.total-published.blank-published['null']
for candidate in cols+['other','valid']:
    check[candidate+'_difference']=check[candidate]-published[candidate]
assert check.filter(like='_difference').abs().max().max()==0
assert published[cols].sum().sum()==pd.read_csv(o/'cee-retrospective.csv').set_index('year').loc[2012,'named']
check.to_csv(o/'reconciliation-2012.csv')
