# -*- coding: utf-8 -*-
"""0CE §2-§3 — egitimde 5 katli CV. On kayit: kohort/lmduz/ON_KAYIT_0CE_landmark_duzeltmesi.md
(commit f5bb1c8, sha256 8c0dbc55...). Kabul: tez-kabul-sinamasi uc kosul + Holm (7 nokta turu)."""
import sys, json, hashlib
import numpy as np
from scipy.stats import wilcoxon
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
import lmduz_veri as V, landmark as L

KIMLIK_SORUNLU = {'denek24', 'denek50', 'denek245', 'denek255', 'denek251'}
AYNI_KISI = {'hasta5': 'denek255', 'hasta7': 'denek245', 'hasta10': 'denek24', 'hasta11': 'denek50'}


def kat(ad):
    return int(hashlib.sha256(AYNI_KISI.get(ad, ad).encode()).hexdigest(), 16) % 5


def cerceve(o, s):
    S = 'sag' if s == 'r' else 'sol'
    return L._duzlem_cerceve(np.asarray(o[1][S], float), np.asarray(o[0]['apex-' + s], float))


def delta(o, e, b, s):
    c, n, u, v = cerceve(o, s); sgn = 1. if s == 'r' else -1.
    w = e[0][b + '-' + s] - o[0][b + '-' + s]
    return np.array([w @ n, w @ u, sgn * (w @ v)])


def uygula(o, b, s, dh):
    c, n, u, v = cerceve(o, s); sgn = 1. if s == 'r' else -1.
    return o[0][b + '-' + s] + dh[0] * n + dh[1] * u + sgn * dh[2] * v


def ogren(veri, b):
    return np.median(np.array([delta(o, e, b, s) for o, e in veri for s in 'rl']), axis=0)


def hata(o, e, b, dh=None):
    return np.mean([np.linalg.norm((o[0][b + '-' + s] if dh is None else uygula(o, b, s, dh)) - e[0][b + '-' + s]) for s in 'rl'])


def ogrenme_kumesi():
    K = []
    for i in list(range(1, 101)) + list(range(201, 301)):
        d = 'denek%d' % i
        if d in V.F_ATLAS or d in KIMLIK_SORUNLU:
            continue
        o, e = V.oto(d), V.elle(d)
        if o is None or e is None or len(e[1]) < 2 or len(o[1]) < 2 or any(b + '-' + s not in e[0] or b + '-' + s not in o[0] for b in V.NOK for s in 'rl'):
            continue
        K.append((d, o, e))
    return K


def sinama(t, y, rng):
    f = t - y; n = len(f)
    p = wilcoxon(t, y).pvalue; yon = f.mean() > 0
    bs = np.array([f[rng.integers(0, n, n)].mean() for _ in range(20000)])
    lo, hi = np.percentile(bs, [2.5, 97.5])
    loo = sum((wilcoxon(np.delete(t, i), np.delete(y, i)).pvalue < 0.05) and (np.delete(f, i).mean() > 0) for i in range(n))
    return dict(n=n, taban_ort=round(float(t.mean()), 3), yeni_ort=round(float(y.mean()), 3), iyilesme_ort=round(float(f.mean()), 3),
                p=float(p), yon=bool(yon), GA=[round(float(lo), 3), round(float(hi), 3)], loo_korunan=int(loo))


if __name__ == '__main__':
    K = ogrenme_kumesi(); rng = np.random.default_rng(20261206)
    print('ogrenme kumesi', len(K))
    sonuc = {}
    for b in V.NOK:
        t, y = [], []
        for k in range(5):
            eg = [(o, e) for d, o, e in K if kat(d) != k]; dh = ogren(eg, b)
            for d, o, e in K:
                if kat(d) == k:
                    t.append(hata(o, e, b)); y.append(hata(o, e, b, dh))
        sonuc[b] = sinama(np.array(t), np.array(y), rng)
        sonuc[b]['dhat_tum'] = [round(float(x), 3) for x in ogren([(o, e) for _, o, e in K], b)]
    # Holm
    ps = sorted(V.NOK, key=lambda b: sonuc[b]['p']); m = len(ps)
    for j, b in enumerate(ps):
        sonuc[b]['p_holm'] = min(1.0, max(min(1.0, sonuc[bb]['p'] * (m - i)) for i, bb in enumerate(ps[:j + 1])))
    for b in V.NOK:
        r = sonuc[b]; n = r['n']
        k1 = r['p_holm'] < 0.05 and r['yon']; k2 = r['GA'][0] > 0; k3 = r['loo_korunan'] >= n - 1
        r['kosul'] = [bool(k1), bool(k2), bool(k3)]; r['aday'] = bool(k1 and k2 and k3)
        print('%-5s n=%d taban %.3f yeni %.3f iyilesme %+.3f GA %s p_holm %.2g loo %d/%d  -> %s  dhat(n,u,v)=%s'
              % (b, n, r['taban_ort'], r['yeni_ort'], r['iyilesme_ort'], r['GA'], r['p_holm'], r['loo_korunan'], n,
                 'ADAY' if r['aday'] else 'degismez', r['dhat_tum']))
    json.dump(dict(ogrenme=[d for d, _, _ in K], sonuc=sonuc), open('/home/claude/an/out/lmduz_cv.json', 'w'), indent=1)
