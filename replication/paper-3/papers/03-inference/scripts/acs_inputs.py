"""Freeze disjoint ACS components and 90% margins from the PRCS 2019–23 summary files.

Supply paths to B15003, B01001 and B15001, respectively, from the 2023 table-based
five-year summary files. See scripts/acquisition/history.py for Census URL pattern.
"""
import sys
import numpy as np
import pandas as pd

def fields(path, prefix, groups):
    rows = {}
    with open(path) as stream:
        for line in stream:
            if not line.startswith(prefix):
                continue
            f = line.split('|')
            row = {}
            for name, cells in groups.items():
                counts = np.array([int(f[2*i-1]) for i in cells])
                margins = np.array([int(f[2*i]) for i in cells])
                assert min(counts) >= 0 and min(margins) >= 0, (f[0], name, counts, margins)
                row[name] = counts.sum()
                row[name+'_moe'] = np.linalg.norm(margins)
            rows[int(f[0][9:])] = row
    return pd.DataFrame.from_dict(rows, orient='index')

degree, age, town = sys.argv[1:]
b = fields(degree, '1500000US72', {'grad': range(22,26), 'other': range(2,22)})
b = b.join(fields(age, '1500000US72', {'early': [*range(7,11), *range(31,35)]}))
m = fields(town, '0500000US72', {'grad': [9,10,50,51], 'other': [*range(4,9), *range(45,50)]})
alloc = pd.read_csv('../../data/research/unit-ei/allocation.csv').query('year==2024')
b = b.loc[np.unique(alloc.bg)]
assert not b.isna().any().any() and len(m)==78
np.testing.assert_array_equal(b.loc[alloc.bg,'early'], alloc.early)
np.testing.assert_array_equal(b['grad'] + b.other + b.early,
                              alloc.groupby('bg').adult18.first().sort_index())
b.to_csv('inputs/acs-blocks.csv', index_label='bg')
m.to_csv('inputs/acs-towns.csv', index_label='id')
