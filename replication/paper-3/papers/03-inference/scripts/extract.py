"""Optional refresh from cached ACS 2023 B15003 summary file and allocation.csv."""
import numpy as np,pandas as pd,sys
moe={}
for line in open(sys.argv[1]):
    if line.startswith('1500000US72'):
        fields=line.split('|')
        moe[int(fields[0][9:])]=np.linalg.norm([float(fields[2*i]) for i in range(22,26)])
a=pd.read_csv('../../data/research/unit-ei/allocation.csv').query('year==2024').copy()
a['moe']=a.bg.map(moe)
assert a.moe.notna().all() and a.moe.max()<10000
a[['code','bg','moe','adult']].to_csv('inputs/uncertainty.csv',index=False)
