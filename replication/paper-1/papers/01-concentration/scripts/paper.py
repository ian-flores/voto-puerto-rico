from pathlib import Path
import pandas as pd
r=Path('public/research')
d=pd.read_csv(r/'paper1/six-returns.csv')
assert len(d)==468 and (d['pair']==d.PNP+d.PPD).all()
x=d.assign(share=d['pair']/d.valid*100).pivot(index='name',columns='year',values='share')
assert x.shape==(78,6) and x.notna().all().all()
x['change']=x[2024]-x[2004]
x['last']=x[2024]-x[2020]
x.sort_values('change').to_csv(r/'paper-municipalities.csv')
a=d.groupby('year')[['PNP','PPD','PIP','pair','valid']].sum()
assert [(x[y]<x[y-4]).sum() for y in [2008,2012,2016,2020,2024]]==[78,0,78,78,51]
assert (x['last']>0).sum()==27 and (x.change<0).all()
rows=''
for y,v in a.iterrows():
 rows+=f'<tr><th>{y}</th><td>{int(v.valid):,}</td>'+''.join(f'<td>{100*v[k]/v.valid:.2f}%</td>' for k in ['PNP','PPD','PIP'])+f'<td><b>{100*v["pair"]/v.valid:.2f}%</b></td></tr>'
bars=''.join(f'<div class="bar"><b>{y-4}–{y}</b><span><i style="width:{100*(x[y]<x[y-4]).mean()}%"></i></span><b>{(x[y]<x[y-4]).sum()} / 78</b></div>' for y in (2008,2012,2016,2020,2024))
dec=pd.read_csv(r/'paper1/decomposition.csv')
tab=''.join(f'<tr><th>{v.start}–{v.end}</th><td>{v.within:+.3f}</td><td>{v.mix:+.3f}</td><td>{v.net:+.3f}</td></tr>' for v in dec.itertuples())
competition=pd.read_csv(r/'paper1/competition.csv')
ct=''
for v in competition.query('id==0').itertuples():
 local=competition[(competition.year==v.year)&(competition.id!=0)]
 count=sum({t.first,t.second}=={'PNP','PPD'} for t in local.itertuples())
 ct+=f'<tr><th>{v.year}</th><td>{v.old:.2f}%</td><td>{v.leaders:.2f}%</td><td>{v.enc:.2f}</td><td>{count} / 78</td></tr>'
est=''
labels=dict(jobs='Covered jobs',business='Establishments',vacancy='Vacancy',seasonal='Seasonal housing',burden='Rent burden ≥30%',severe='Rent burden ≥50%',netPR='Internal balance',arrival='US arrivals',growth='Population growth',aid='FEMA obligations')
models=pd.read_csv(r/'context/bayes-slopes.csv').query("party=='pair' and model=='spatial' and period=='pooled'")
robust=pd.read_csv(r/'paper1/sensitivity.csv').query("party=='pair'").set_index('key')
for v in models.itertuples():
 est+=f'<tr><th>{labels[v.key]}</th><td>{v.mean:+.2f}</td><td>{v.low:+.2f} to {v.high:+.2f}</td><td>{robust.loc[v.key,"coef"]:+.2f}</td></tr>'
checks=pd.read_csv(r/'paper1/challenges.csv')
review=''
for mode,t,label in [('all',0,'Sign only'),('all',.5,'Over 0.50 points'),('all',1,'Over 1 point'),('all',2,'Over 2 points'),('named',0,'Listed options'),('territory',0,'Territory leaders'),('grouped',0,'Alliance grouped'),('ordinary',0,'Ordinary units'),('special',0,'Special units')]:
 v=checks[(checks['mode']==mode)&(checks.threshold==t)].iloc[0]
 review+=f'<tr><th>{label}</th><td>{v.municipalities}</td><td>{v.vote_share:.2f}%</td><td>{v.overlap}</td></tr>'
streams=pd.read_csv(r/'paper1/streams.csv')
cells=''
for y,g in streams.groupby('year'):
 a,b=g.sort_values('type').itertuples(index=False)
 cells+=f'<tr><th>{y}</th><td>{int(b.votes):,}</td><td>{b.wt:.2f}%</td><td>{a.H_pct:.2f}%</td><td>{b.H_pct:.2f}%</td></tr>'
econ=''
for v in pd.read_csv(r/'paper1/economic-models.csv').query("outcome=='pair' and scope=='full'").itertuples():
 econ+=f'<tr><th>{labels.get(v.indicator,"Establishments")}</th><td>{v.coef:+.3f}</td><td>{v.low:+.3f} to {v.high:+.3f}</td></tr>'
template=Path('public/research/paper-template.txt').read_text()
ledger=pd.read_csv(r/'paper1/ledger.csv')
cells2=''
for v in ledger.itertuples(index=False):
 cells2+=f'<tr><th>{v.year}</th>'+''.join('<td>'+('—' if pd.isna(x) else f'{x:.2f}')+'</td>' for x in v[1:])+'</tr>'
template=template.replace('LEDGERDATA',cells2)
html=(template.replace('STREAMROWS',cells).replace('ECONROWS',econ).replace('REVIEWROWS',review).replace('COMPETITION',ct).replace('ESTIMATES',est).replace('DECOMP',tab).replace('ROWS',rows).replace('BARS',bars))

from publishing import save_html
save_html(html,r/'paper.html')
