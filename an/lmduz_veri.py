# -*- coding: utf-8 -*-
"""0CE landmark duzeltmesi — veri yukleyici (tek kaynak).
oto(d): guncel hattin (Y kurali) otomatik landmarklari + rim egrileri, OZGUN BT cercevesinde
        (tam_olcum_paket.sh'deki geri cevirmenin birebiri).
elle(d): arastirmacinin duzeltilmis landmarklari + egrileri (egitim/<d>, params.load_scene).
"""
import sys, os, json, glob
import numpy as np
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
import params

AN = '/home/claude/an'; EG = '/home/claude/egitim'
NOK = ('mso', 'fmo', 'ek', 'o', 'd', 'mf', 'apex')
F_ATLAS = set(['denek%d' % i for i in range(1, 21)] + ['denek%d' % i for i in range(201, 221)]) - {'denek15', 'denek204', 'denek211'}


def _ad(b):
    b = b.replace('OTO_', '').replace('apeks', 'apex')
    for a, c in (('fso-', 'mso-'), ('mfo-', 'fmo-')):
        if b.startswith(a):
            b = c + b[len(a):]
    return b


def _oku(f):
    m = json.load(open(f))['markups'][0]
    P = np.array([c['position'] for c in m['controlPoints']], float)
    if m.get('coordinateSystem', 'LPS') == 'RAS':
        P = P * [-1, -1, 1]
    return P                                           # LPS


def oto(d):
    """-> (lm{ad: LPS(3,)}, egri{'sag','sol': LPS(n,3)}) ya da None"""
    fy = '%s/out/kohortY/%s.json' % (AN, d)
    if not os.path.exists(fy):
        return None
    Y = json.load(open(fy))
    if Y.get('durum') != 'BITTI' or not Y.get('mrk'):
        return None
    A = Y['secim'] == 'A'
    if not A:
        R = np.array(Y['hizalama']['R']); c = np.array(Y['hizalama']['merkez'])
    lm0, eg0 = params.load_scene(Y['mrk'])             # RAS (hizali cerceve; A ise ozgun)
    geri = (lambda P: P) if A else (lambda P: (np.asarray(P, float) - c) @ R + c)
    lm = {_ad(a): geri(np.asarray(v, float).reshape(-1, 3))[0] for a, v in lm0.items()}
    eg = {}
    for S in ('sag', 'sol'):
        for a, v in eg0.items():
            if a.lower().endswith(S):
                eg[S] = geri(v)
    return lm, eg, Y['secim']


def elle(d):
    k = EG + '/' + d
    if not os.path.isdir(k):
        return None
    lm, eg = params.load_scene(k)
    lm = {_ad(a): np.asarray(v, float).reshape(-1, 3)[0] for a, v in lm.items()}
    E = {}
    for S in ('sag', 'sol'):
        for a, v in eg.items():
            al = a.lower()
            if al.endswith(S) or ('_' + S) in al:
                E[S] = np.asarray(v, float)
    return lm, E
