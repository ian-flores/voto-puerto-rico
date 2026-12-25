from pathlib import Path
import pandas as pd
def read(name):return pd.read_csv('results/'+name+'.csv')
elements={}
import sys
from functools import partial
sys.path.insert(0,str(Path('../../tools').resolve()))
import publishing
table=partial(publishing.table,elements)
fig=partial(publishing.fig,elements)
def fmt(*args):return [f'{v:.2f}'.replace('-','−') for v in args]
u=read('bounds').query("rate==1 and party=='PIP'")
g=u.query("level=='unit'")
table('sample','Table 1. Ordinary units eligible for the education comparison','Year|Units|Votes|Degree %|PIP %',[[i.year,i.n,f'{int(i.votes):,}',*fmt(i.graduate,i.observed)] for i in g.itertuples()],'Degree % is the assumed share of graduate ballots, weighted by valid votes. The PIP column reports the observed gubernatorial ballot line.')
sl=read('places').query("party=='PIP'").set_index(['year','level'])
table('geography','Table 2. The geographic gradient and its implications','Year|Slope|Sorting|Lower|Upper|Tipping',[[i.year,*fmt(sl.loc[(i.year,'unit'),'slope'],i.sorting,i.low,i.high,i.tip)] for i in g.itertuples()],'Unit slopes give vote-share points per ten points of educational attainment. Other columns are pooled differences or thresholds in points. Bounds use only margins and the reference ballot composition.')
g=read('fits').set_index('model')
table('models','Table 3. Models for the 2024 Dalmau gap on ordinary ballots','Model|Pooled|2.5%|97.5%|Local',[[label,*fmt(*g.loc[k,['island_gap','island_gap_low','island_gap_high','within_gap']])] for k,label in [('town','Pooled areas'),('unit','Independent'),('cluster','Contextual'),('flat','No slope'),('matched','Matched')]],'Pooled estimates and percentiles are in points. Local is the vote-weighted average within areas. The first row aggregates identical ballots by municipality. Matched changes the sample.')
survey=pd.read_csv('../../data/research/surveys/published.csv').query("dimension=='education'").set_index(['wave','label'])
rows=[]
for p,n in zip(['PIP','PNP','PPD','PD'],['Dalmau','González','Ortiz','Jiménez']):
    f,h=[survey.loc[(v,'higher'),p]-survey.loc[(v,'school'),p] for v in ['feb','nov']]
    rows.append([n,*[f'{v:.1f}'.replace('-','−') for v in (f,survey.loc[('nov','higher'),p],survey.loc[('nov','school'),p],h)]])
table('polls','Table 4. Published AtlasIntel voting intentions in 2024','Candidate|Feb. gap|Nov. higher|Nov. school|Nov. gap',rows,'Within-group percentages retain all responses. Gaps subtract primary or secondary schooling from higher education. February uses scenario 3.')
g=read('joint').query('level=="unit" and rate==1')
table('joint','Table 5. How much local separation does each account require?','Target|PIP|PNP|PPD|Other|Minimum',[[n,*fmt(i.PIP,i.PNP,i.PPD,i.other,i.minimum)] for i,n in zip(g.itertuples(),['Zero','Direct','Midpoint','Nested','Contextual','No slope'])],'Entries through Other are proposed pooled education gaps in points. Minimum is the smallest possible maximum absolute local contrast across all choices and units.')
g=read('simulation').set_index(['world','model'])
rows=[]
for k,l in [('simple','Common'),('no_preference','None'),('context','Trend'),('mixed','Mixed')]:
    f=g.loc[(k,'unit_flat')];t=g.loc[(k,'unit_trend')]
    rows.append([l,*fmt(f.mae,t.mae),f'{100*f.coverage:.1f}',f'{100*t.coverage:.1f}'])
table('simulation','Table 6. Performance on 200 simulated elections without polling data','Scenario|Error, no slope|Error, contextual|Cover, no slope|Cover, contextual',rows,'Error is mean absolute error in points across four choices and 50 elections per scenario. Coverage is the percent of realized gaps inside the central 95% intervals. Both models include municipal effects.')
fig('scatter','Figure 1. Degree attainment and Dalmau support in 2024','Each point represents one eligible electoral unit. The line minimizes squared differences weighted by valid votes. Neither axis reports how degree holders voted.')
fig('bounds','Figure 2. Which pooled gaps remain possible?','Shading shows all possible pooled Dalmau gaps as the permitted absolute local difference increases. The vertical line marks the first inclusion of zero.')
fig('intervals','Figure 3. Same ordinary ballots, different education estimates','Points and lines are posterior means and central 95% intervals. The top row uses the same votes aggregated to municipalities. Positive values imply more support among graduates.')
fig('errors','Figure 4. The cost of omitting the local education slope','Positive paired differences favor the contextual specification. Dots show mean error differences across choices for each synthetic election. Diamonds summarize 50 elections per scenario.')
g=read('ledger')
table('ledger','Series table. One ballot line across five vote universes','Year|All|Ord|Elig|Code|Direct|Special',[[r.year,*['—' if pd.isna(v) else fmt(v)[0] for v in r[1:]]] for r in g.itertuples(index=False)],'All columns except Special give the PIP share of the indicated vote universe in percent. Dashes mark years outside the unit model.')
c=pd.read_csv('../../data/research/unit-ei/estimates.csv').query("year==2024 and group=='degree'").pivot(index='model',columns='party',values='island_gap')
choices=['PIP','PNP','PPD','other']
labels={'cluster':'Contextual','flat':'No slope','town':'Pooled areas','unit':'Independent',
        'low':'Rate 0.75','high':'Rate 1.25','wide':'Wider prior','screen':'Vote screen',
        'matched':'Matched','age25':'Degrees 25+'}
assert set(labels)==set(c.index)
table('choices','Table 3a. Pooled gaps by specification in 2024','Fit|PIP|PNP|PPD|Other',
      [[name,*fmt(*c.loc[k,choices])] for k,name in labels.items()],
      'The first two fits differ in the baseline education term. Pooling aggregates votes by municipality. Independent drops municipal effects. Rate varies relative graduate participation. The last four rows widen the prior, screen excess votes, restrict to historical matches or omit graduates under 25.')
g=read('composition')
cols=['slope','tip','contextual','no_slope']
rows=[]
for k,label in [('reference','Reference'),('inverse','Against PIP'),('aligned','With PIP')]:
    rows.append([label,*fmt(*g.loc[g.scenario==k,cols].iloc[0])])
for k,label in [(.025,'2.5th pct.'),(.5,'Median'),(.975,'97.5th pct.')]:
    rows.append([label,*fmt(*g.loc[g.scenario=='joint',cols].quantile(k))])
table('composition','Table 3b. How education estimates affect the Dalmau gap',
      'Scenario|Slope|Tipping point|Contextual|No slope',rows,
      'The first three rows use published counts and vary the allocation of young graduates. The last three give column percentiles across 100 paired perturbations. Slope is per ten education points. The final columns give posterior means in points. A fresh integration puts the reference contextual gap 0.01 point from Table 3.')
d=read('stress')
d['error']=(d.estimate-d.truth).abs()
a=d.groupby(['world','trend'])[['error','width','covered']].mean()
generators={'cluster':'Contextual','flat':'No slope','nonlinear':'Quadratic','slope':'Fixed PIP gap'}
table('stress','Table 9. Four-choice predictive stress tests','Generator|Refitted model|Error|Width|Cover %',
      [[generators[k],labels['cluster' if j else 'flat'],*fmt(r.error,r.width,100*r.covered)] for (k,j),r in a.iterrows()],
      'Twelve elections per generator. Error is the mean absolute gap error and width the mean central 95% interval width, both in points. Coverage pools four dependent choices per election. The fixed PIP gap generator holds the local contrast constant.')
rows=[]
for r in read('slope-check').sort_values(['party','model']).itertuples():
    count=r.at_or_above if r.observed>0 else r.at_or_below
    rows.append([r.party.capitalize() if r.party=='other' else r.party,labels[r.model],*fmt(r.observed,r.median),
                 ' to '.join(fmt(r.low,r.high)),f'{count:,}'])
table('slopecheck','Table 7. Do simulated elections reproduce the education gradient?',
      'Choice|Model|Observed|Median|95% range|Tail count',rows,
      'Slopes give vote-share points per ten points of graduate share. The range spans predictive percentiles 2.5 and 97.5. Counts out of 6,000 include slopes at least as positive as observed for PIP or at least as negative for the other choices.')
fig('refit','Figure 5. The observed disagreement is easier to reproduce with a contextual effect',
    'Each mark gives the contextual estimate and its 95% interval width for one simulation. The observed election lies among estimates from the contextual generator. The other generator usually yields a positive estimate and a much wider interval.')
g=read('municipal').query("seed==4242 and scale in [0,1]").set_index(['model','scale','term','party'])
def span(r):
    return ' to '.join(fmt(r.low,r.high))
rows=[]
for scale in [0,1]:
    for model in ['cluster','flat']:
        for term in ['within','between']:
            r=g.loc[(model,scale,term,'PIP')]
            rows.append([labels[model], 'Yes' if scale else 'No',term.title(),*fmt(r.observed,r['median']),span(r)])
table('municipal','Table 8a. The original models miss the gradient between municipalities',
      'Baseline|Mean term|Slope|Observed|Median|95% range',rows,
      'The mean term adds municipal education. Slopes give PIP points per ten education points. Each median and range summarizes 3,000 predictive elections for the indicated fit.')
rows=[]
for model in ['cluster','flat']:
    r=g.loc[(model,1,'overall','PIP')]
    other=g.loc[(model,1,'overall','PPD')]
    rows.append([labels[model],*fmt(r['median']),span(r),span(other),*fmt(r.gap),' to '.join(fmt(r.gap_low,r.gap_high))])
table('extended','Table 8b. Adding municipal education leaves the two estimates far apart',
      'Baseline|PIP slope|PIP range|PPD range|Gap|Gap interval',rows,
      'Slope is the predictive median. Ranges are central 95% predictions for overall geographic slopes. The last columns show the PIP graduate gap and its central 95% posterior interval in points.')
diagnostics = read("municipal-diagnostics").query("seed==4242 and scale in [0,1]")
rows = []
for scale in (0, 1):
    for model in ("cluster", "flat"):
        subset = diagnostics.query("model==@model and scale==@scale")
        counts = subset.groupby("family").outside.agg(["sum", "size"])
        rows.append([labels[model], "Yes" if scale else "No", *[
            f"{counts.loc[k,'sum']} of {counts.loc[k,'size']}" for k in ("decile", "shape")
        ]])
table("diagnostics", "Table 8c. Observed statistics outside the 95% predictive ranges",
      "Baseline|Municipal mean|Decile means|Residual moments", rows,
      "Each model generates 3,000 elections. We compare four choices in ten education deciles and two moments of each of three log-ratio residuals. The ranges are pointwise. Checks within an election are dependent.")
publishing.render(3,'From Places to Voters? · Voto PR','<a href="../paper.html#series">Series</a><a href="../unit-ei.html">Unit models</a><a href="../surveys.html">Polls</a><a href="manuscript.pdf">PDF</a><a href="manuscript.docx">Word</a><a href="replication.zip">Replication</a><a href="results/joint.csv">Joint tests CSV</a><a href="results/slope-check.csv">Slopes CSV</a><a href="results/refit-pairs.csv">Refits CSV</a><a href="results/municipal.csv">Municipal fits CSV</a><a href="results/municipal-diagnostics.csv">Predictive checks CSV</a>',elements)
