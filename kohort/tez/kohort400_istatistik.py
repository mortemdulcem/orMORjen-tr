# -*- coding: utf-8 -*-
"""0CG §5: kor tanimlayici istatistik + sag-sol karsilastirmasi. Cinsiyet KULLANILMAZ.
Birincil: analize_girer==1 (butun olcumler). Duyarlilik: ayrica isaretli==0."""
import csv, math, sys
import numpy as np
from scipy import stats
K = '/home/claude/ormorjen-tr/kohort/tez'
R = list(csv.DictReader(open(K + '/kohort400.csv', encoding='utf-8')))
CIFT = ['OW', 'OH', 'derinlik', 'hacimK', 'hacim', 'OI', 'APalan', 'APcevre', 'kal_sup', 'kal_inf', 'kal_med', 'kal_lat']
TEK = ['IOD_mf', 'IOD_d', 'BOW_ek', 'BOW_fmo', 'centroid', 'AI_OW', 'AI_OH', 'AI_derinlik', 'AI_hacim', 'AI_OI', 'AI_APalan', 'AI_APcevre']
DEG = [p + '_' + t for p in CIFT for t in ('sag', 'sol', 'ort')] + TEK

def sayi(x):
    try:
        v = float(x); return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None

def tanim(rows, ad):
    out = []
    for v in DEG:
        a = np.array([sayi(r[v]) for r in rows if sayi(r[v]) is not None])
        if len(a) < 3:
            out.append({'kume': ad, 'degisken': v, 'n': len(a)}); continue
        q1, md, q3 = np.percentile(a, [25, 50, 75])
        out.append({'kume': ad, 'degisken': v, 'n': len(a), 'ort': round(a.mean(), 3), 'SS': round(a.std(ddof=1), 3),
                    'ortanca': round(md, 3), 'Q1': round(q1, 3), 'Q3': round(q3, 3), 'min': round(a.min(), 3),
                    'maks': round(a.max(), 3), 'shapiro_p': float('%.3g' % stats.shapiro(a).pvalue)})
    return out

def taraf(rows, ad):
    out = []
    for p in CIFT:
        pr = [(sayi(r[p + '_sag']), sayi(r[p + '_sol'])) for r in rows]
        pr = np.array([x for x in pr if None not in x])
        if len(pr) < 3: continue
        d = pr[:, 0] - pr[:, 1]; n = len(d)
        normal = stats.shapiro(d).pvalue >= 0.05
        if normal:
            p_ = stats.ttest_rel(pr[:, 0], pr[:, 1]).pvalue; test = 'eslestirilmis t'
        else:
            p_ = stats.wilcoxon(pr[:, 0], pr[:, 1]).pvalue; test = 'Wilcoxon'
        se = d.std(ddof=1) / math.sqrt(n); tc = stats.t.ppf(0.975, n - 1)
        out.append({'kume': ad, 'degisken': p, 'n': n, 'sag_ort': round(pr[:, 0].mean(), 3), 'sol_ort': round(pr[:, 1].mean(), 3),
                    'fark_ort(sag-sol)': round(d.mean(), 3), 'GA95_alt': round(d.mean() - tc * se, 3), 'GA95_ust': round(d.mean() + tc * se, 3),
                    'fark_ortanca': round(float(np.median(d)), 3), 'dz': round(d.mean() / d.std(ddof=1), 3), 'sinama': test, 'p': float('%.3g' % p_)})
    m = len(out); ps = np.array([o['p'] for o in out]); sira = np.argsort(ps); q = np.empty(m)
    q[sira] = np.minimum.accumulate((ps[sira] * m / np.arange(1, m + 1))[::-1])[::-1]
    for o, qq in zip(out, q):
        o['bonferroni_alfa'] = round(0.05 / m, 5); o['bonferroni_anlamli'] = int(o['p'] < 0.05 / m)
        o['BH_q'] = float('%.3g' % min(qq, 1)); o['BH_anlamli'] = int(qq < 0.05)
    return out

ana = [r for r in R if r['analize_girer'] == '1']
duy = [r for r in ana if r['isaretli'] == '0']
T = tanim(ana, 'birincil') + tanim(duy, 'duyarlilik'); S = taraf(ana, 'birincil') + taraf(duy, 'duyarlilik')
for ad, L in (('tanimlayici', T), ('sag_sol', S)):
    keys = list(dict.fromkeys(k for x in L for k in x))
    with open(K + '/istatistik_%s.csv' % ad, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(L)
print('birincil n =', len(ana), '| duyarlilik n =', len(duy))
