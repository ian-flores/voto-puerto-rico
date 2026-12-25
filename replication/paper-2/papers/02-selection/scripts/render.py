from pathlib import Path
import pandas as pd
def read(name):return pd.read_csv('results/'+name+'.csv')
s=read('shares')
elements={}
import sys
from functools import partial
sys.path.insert(0,str(Path('../../tools').resolve()))
import publishing
table=partial(publishing.table,elements)
fig=partial(publishing.fig,elements)
def fmt(*args):return [f'{v:.2f}'.replace('-','−') for v in args]
fig('coverage','Figure 1. Municipal weight in the 182-unit panel relative to ordinary votes, 2024','A ratio of one indicates proportional representation. Ratios compare municipal shares of the two vote totals. Offshore islands west of the main island lie outside the displayed extent.')
fig('trend','Figure 2. PNP and PPD combined share of ordinary votes (%)','Each point pools the valid votes in that series. The smaller series uses experimental links throughout.')
fig('gap','Figure 3. PIP discrepancy against all ordinary units, percentage points','The dashed series applies the 2012 municipal weights of the 182 matches to full municipal returns. It requires no early unit links.')
fig('weights','Figure 4. PIP discrepancies after demographic adjustment, percentage points','All series use the same complete-data target within an election. The two adjusted estimates coincide by construction in 2012.')
rows=[]
for k,l in [('code','Codes'),('90','90%'),('95','95%'),('98','98%'),('99','99%'),('direct','Direct')]:
    g=s.query('panel==@k and party=="PIP"').set_index('year')
    v=g.loc[2024]
    rows.append([l,int(v.n),int(v.towns),*fmt(v.pct,g.loc[2004].gap,v.gap)])
table('screen','Table 1. Extending the 182 matches by different geographic rules','Rule|Units|Towns|2024 %|Gap 2004|Gap 2024',rows,'2024 % is the fraction of ordinary votes covered, in percent. Gaps are PIP percentage points. Percentage rules apply to both 2000–2010 measures. Direct adds the 2000–2024 test to the 98% rule.')
g=s.query('panel=="direct" and party=="pair"')
table('series','Table 2. The 51 candidates and the complete ordinary electorate','Year|All units|Votes in 51|Vote %|Pair in 51|Pair in all|Gap',[[v.year,f'{v.units:,}',f'{int(v.votes):,}',*fmt(v.pct,v.matched,v.full,v.gap)] for v in g.itertuples()],'All units counts ordinary units. Vote % measures coverage. Pair columns report combined PNP and PPD percentages. The gap is measured in points.')
g=s.query('panel=="main" and year==2024')
table('decomposition','Table 3. Selection discrepancies for the 182 matches in 2024','Line|Panel %|Full %|Within|Mix|Omission|Gap',[[v.party.upper(),*fmt(v.matched,v.full,v.within,v.mix,v.omitted,v.gap)] for v in g.itertuples()],'Within, mix and omission are in percentage points. They sum to the gap before rounding. Pair combines PNP and PPD.')
g=read('fixed').query('panel=="four"').pivot(index='year',columns='party',values='fixed_gap')
table('fixed','Table 4. Discrepancies from a fixed municipal distribution','Year|PNP|PPD|Pair|PIP',[[i,*fmt(v.PNP,v.PPD,v.pair,v.PIP)] for i,v in g.iterrows()],'Municipal shares at each election receive the 2012 weights of the 182 matches. Entries subtract the contemporaneous all-municipality benchmark, in points.')
g=read('balance').query('year==2024')
table('balance','Table 5. Characteristics of selected and remaining units in 2024','Indicator|Selected|Remaining|Std. gap',[[k,*fmt(v.selected,v.other,v.smd)] for k,v in zip(['Degree','Poverty','Age 65+','Owners','Jobless','Registered'],g.itertuples())],'Unit means in percent except registered counts. The standardized gap divides the mean difference by the square root of the average group variance.')
g=read('calibration').query('party=="PIP"')
table('calibration','Table 6. PIP errors and the concentration of annual weights','Year|Target n|Raw|Annual|Transfer|Eff. n|Max %',[[v.year,v.n,*fmt(v.raw,v.adjusted,v.transfer,v.ess,v.max_pct)] for v in g.itertuples()],'Errors are in points. Eff. n and Max % describe annual calibration weights. Transfer retains the 2012 multipliers.')
g=read('slopes').query('party=="PIP"')
table('slopes','Table 7. Education gradients for the PIP line','Year|Panel|Full|Difference|2.5%|97.5%',[[v.year,*fmt(v.matched,v.full,v.gap,v.low,v.high)] for v in g.itertuples()],'Intervals are pointwise, with no adjustment for multiple comparisons. Coefficients in vote-share points per five points of attainment. Last columns are paired municipality bootstrap percentiles of the difference.')
g=read('ledger')
table('ledger','Series table. One ballot line across five vote universes','Year|All|Ord|Elig|Code|Direct|Special',[[r.year,*['—' if pd.isna(v) else fmt(v)[0] for v in r[1:]]] for r in g.itertuples(index=False)],'All columns except Special give the PIP share of the indicated vote universe in percent. Dashes mark years outside the unit model.')
d=read('random').query("design=='uniform'").set_index('year')
g=read('scale').query("panel=='code'")
table('tilt','Table 2a. PIP error in the 182-unit series','Year|Points|Relative %|Log odds|Draw 2.5%|Draw 97.5%',[[r.year,*fmt(r.gap,r.relative),f'{r.log_odds:.3f}',*fmt(d.loc[r.year,'low'],d.loc[r.year,'high'])] for r in g.itertuples()],'Draw columns are uniform-sample differences from the ordinary share, in points. The first two rows use the code extension.')
g=read('sweep').query("crs=='degrees' and year==2024")
table('sweep','Table 8. Four-election matching rules and 2024 PIP error','Cutoff %|Units|Towns|Votes %|Gap',[[f'{100*r.threshold:g}',r.n,r.towns,*fmt(r.coverage,r.gap)] for r in g.itertuples()],'Coverage uses all ordinary votes. The gap is the screened share minus the ordinary share in percentage points.')
g=read('interpolation')
table('interpolation','Table 7a. Redistributing precinct votes to ordinary units',
      'Year|Units|PIP shift %|Error|Observed|Allocated',
      [[r.year,r.units,*fmt(r.pip_distance,r.mae,r.observed_slope,r.imputed_slope)] for r in g.itertuples()],
      'Shift is the fraction of PIP votes needed to reconcile local counts. Error is the vote-weighted mean absolute share error in points. Slopes give PIP points per five education points before and after allocation.')
g=read('link-bounds')
table('linksensitivity','Table 8a. How much can unknown early unit identities change the trend?',
      'Start|Choice|Linked|Minimum|Maximum',
      [[r.year,'PNP + PPD' if r.party=='pair' else r.party,*fmt(r.change,r.change_low,r.change_high)] for r in g.itertuples()],
      'Entries are panel change minus ordinary change through 2024, in points. A positive entry for the historical pair means the panel understates its decline. The bounds hold municipal counts fixed.')
publishing.render(2,'Who Gets Left Off the Map? · Voto PR','<a href="../paper.html#series">Series</a><a href="../selection.html">Selection audit</a><a href="manuscript.pdf">PDF</a><a href="manuscript.docx">Word</a><a href="replication.zip">Replication</a><a href="results/six.csv">Six-election CSV</a><a href="results/link-bounds.csv">Link bounds CSV</a>',elements)
