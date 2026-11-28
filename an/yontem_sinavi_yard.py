import numpy as np

def ad_duzelt(lm, eg):
    for s in 'rl':
        for a, b in (('apeks-', 'apex-'), ('fso-', 'mso-'), ('mfo-', 'fmo-')):
            if a + s in lm and b + s not in lm:
                lm[b + s] = lm.pop(a + s)
    E = {}
    for S in ('sag', 'sol'):
        k = sorted(x for x in eg if x == S or x.endswith('_' + S) or x.endswith(S))
        if not k and S == 'sag':
            k = [x for x in eg if x in ('sağ', 'sa')]
        if k:
            E[S] = np.asarray(eg[k[0]], float)
    return {k: np.asarray(v, float) for k, v in lm.items()}, E


