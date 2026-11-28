# -*- coding: utf-8 -*-
"""0BW §4 degerlendirmesi: A ve F kollarini arastirmaci olcumune (ELLE) karsi karsilastirir.
Olcutler on kayittan aynen (claude/0BW-...md §4). Cikti: out/0BW/sonuc.json + ekran ozeti."""
import json, os, csv
import numpy as np

AN = '/home/claude/an'; REPO = '/home/claude/ormorjen-tr/kohort'
SINAV = open(AN + '/out/0BW_sinav_kume.txt').read().split()
BASARISIZ = 'denek9 denek15 denek28 denek49 denek55 denek58 denek62 denek74 denek80 denek82 denek88 denek204 denek211 denek241 denek248'.split()
OLC = {'OW_ort': ('OW_sag', 'OW_sol'), 'OH_ort': ('OH_sag', 'OH_sol'), 'IOD_d': ('IOD_d',), 'IOD_mf': ('IOD_mf',),
       'BOW_ek': ('BOW_ek',), 'BOW_fmo': ('BOW_fmo',), 'hacim_ort': ('hacim_sag', 'hacim_sol')}
K98 = {r['denek']: r for r in csv.DictReader(open(REPO + '/kohort_98.csv', encoding='utf-8'))}


def sayi(x):
    try:
        v = float(x); return v if np.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def A_al(d):
    if int(d[5:]) < 200:
        f = '%s/out/erkekA/%s_OLCUM.json' % (AN, d)
        return json.load(open(f))['olcum'] if os.path.exists(f) else None
    return K98.get(d)


def F_al(d):
    R = json.load(open('%s/out/0BW/F/%s.json' % (AN, d)))
    if R['durum'] == 'KAPI_A':
        return A_al(d), 'KAPI_A'
    return (R['olcum'] if R['durum'] == 'BITTI' else None), R['durum']


def hatalar(O, G):
    if O is None:
        return None
    h = {}
    for m, ks in OLC.items():
        v = [abs(sayi(O.get(k)) - G[k]) for k in ks if sayi(O.get(k)) is not None and G.get(k) is not None]
        h[m] = float(np.mean(v)) if len(v) == len(ks) else None
    h['_OW'] = max(abs(sayi(O.get(k)) - G[k]) for k in ('OW_sag', 'OW_sol')) if all(sayi(O.get(k)) is not None for k in ('OW_sag', 'OW_sol')) else None
    h['_hac'] = max(abs(sayi(O.get(k)) - G[k]) for k in ('hacim_sag', 'hacim_sol')) if all(sayi(O.get(k)) is not None for k in ('hacim_sag', 'hacim_sol')) else None
    return h


def felaket(h):
    return h is None or h['_OW'] is None or h['_hac'] is None or h['_OW'] > 5 or h['_hac'] > 3


SAT = {}
for d in SINAV:
    G = json.load(open('%s/elle_duzeltme/%s_ELLE_OLCUM.json' % (REPO, d)))['olcum']
    FO, fd = F_al(d)
    hA, hF = hatalar(A_al(d), G), hatalar(FO, G)
    SAT[d] = dict(F_durum=fd, A=hA, F=hF, felA=felaket(hA), felF=felaket(hF))

ort = [d for d in SINAV if SAT[d]['A'] and SAT[d]['F']]
oran = {}
for m in OLC:
    a = [SAT[d]['A'][m] for d in ort if SAT[d]['A'][m] is not None and SAT[d]['F'][m] is not None]
    f = [SAT[d]['F'][m] for d in ort if SAT[d]['A'][m] is not None and SAT[d]['F'][m] is not None]
    oran[m] = dict(MAE_A=round(float(np.mean(a)), 3), MAE_F=round(float(np.mean(f)), 3), oran=round(float(np.mean(f) / np.mean(a)), 3), n=len(a))
gm = float(np.exp(np.mean([np.log(v['oran']) for v in oran.values()])))
fA = sum(SAT[d]['felA'] for d in SINAV); fF = sum(SAT[d]['felF'] for d in SINAV)
b_ok = sum(not SAT[d]['felF'] for d in BASARISIZ)
O1, O2, O3 = gm < 1.0, fF <= fA, b_ok >= 10
kontrol = [d for d in SINAV if d not in BASARISIZ]
S = dict(n_ortak=len(ort), oran=oran, geo_ort=round(gm, 3), Ö1=O1,
         felaket_A=fA, felaket_F=fF, Ö2=O2, basarisiz_felaketsiz_F=b_ok, Ö3=O3,
         karar='F BENIMSENIR' if (O1 and O2 and O3) else 'F GIRMEZ',
         kapi_A=[d for d in SINAV if SAT[d]['F_durum'] == 'KAPI_A'],
         F_durdu=[d for d in SINAV if SAT[d]['F_durum'] not in ('BITTI', 'KAPI_A')],
         basarisiz=[(d, SAT[d]['F_durum'], SAT[d]['felA'], SAT[d]['felF']) for d in BASARISIZ],
         kontrol_felaket_A=sum(SAT[d]['felA'] for d in kontrol), kontrol_felaket_F=sum(SAT[d]['felF'] for d in kontrol),
         olgu=SAT)
json.dump(S, open(AN + '/out/0BW/sonuc.json', 'w'), ensure_ascii=False, indent=1, default=float)
print(json.dumps({k: v for k, v in S.items() if k != 'olgu'}, ensure_ascii=False, indent=1, default=float))
