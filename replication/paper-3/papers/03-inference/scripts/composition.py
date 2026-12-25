"""PRCS sensitivity scenarios. Model refits run only in the repository or full archive."""
import numpy as np
import pandas as pd
from scipy import sparse

def margins(folder, z, count=100):
    """Return the reference, component draws, and two within-town imputation scenarios."""
    bg = pd.read_csv(folder/'acs-blocks.csv').set_index('bg')
    town = pd.read_csv(folder/'acs-towns.csv').set_index('id')
    alloc = pd.read_csv(folder/'uncertainty.csv')
    assert z.key.is_unique
    take = z.set_index('key').index.get_indexer(alloc.code)
    ix = bg.index.get_indexer(alloc.bg)
    mid = town.index.get_indexer(z.id)
    assert ix.min() >= 0 and mid.min() >= 0
    ok = take >= 0
    A = sparse.coo_matrix((alloc.adult[ok], (take[ok], ix[ok])),
                          shape=(len(z), len(bg))).tocsr()
    rng = np.random.default_rng(95321)

    def draw(data, cols, perturb):
        n = data[cols].values
        if perturb:
            err = data[[c+'_moe' for c in cols]].values/1.645
            n = np.maximum(n + rng.normal(size=n.shape)*err, 0)
        return n

    for i in range(-1, count):
        graduate, other, early = (A@draw(bg, ['grad','other','early'], i>=0)).T
        g, h = draw(town, ['grad','other'], i>=0).T
        rate = (g/(g+h))[mid]
        adult = graduate+other+early
        assert np.min(adult)>0 and np.isfinite(rate).all()
        x = (graduate+early*rate)/adult
        if i < 0:
            np.testing.assert_allclose(adult, z.adult, atol=1e-6)
            np.testing.assert_allclose(graduate, z.degree25, atol=1e-6)
            np.testing.assert_allclose(x, z.degree/z.adult, atol=1e-8)
            yield 'reference', i, x
            # Preserve each town's imputed graduate count among eligible units.
            # Move rates with local support by at most +/- half the smaller group share.
            vote = (z.PIP/z.valid).values
            total = np.bincount(mid, weights=early)
            mean = np.bincount(mid, weights=early*vote)/np.maximum(total, 1.e-12)
            dev = vote-mean[mid]
            radius = np.zeros(len(town))
            np.maximum.at(radius, mid, abs(dev))
            delta = .5*np.minimum(rate, 1-rate)*dev/np.maximum(radius[mid],1.e-12)
            for sign,label in [(-1,'inverse'), (1,'aligned')]:
                r = rate + sign*delta
                np.testing.assert_allclose(np.bincount(mid, weights=early*r),
                                           np.bincount(mid, weights=early*rate),atol=1e-8)
                yield label, i, (graduate+early*r)/adult
        else:
            yield 'joint', i, np.clip(x, .001, .999)
