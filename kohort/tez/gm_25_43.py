# -*- coding: utf-8 -*-
"""0CG §9: parametre 25-43 (393 denek, arastirmaci landmarklari). Cinsiyet KULLANILMAZ."""
import json, csv, math
import numpy as np
from scipy import stats
K = '/home/claude/ormorjen-tr/kohort/tez'
LM = json.load(open(K + '/landmark12_393.json'))
R = {r['denek']: r for r in csv.DictReader(open(K + '/kohort400.csv', encoding='utf-8')) if r['analize_girer'] == '1'}
NOK = ['d', 'mf', 'fmo', 'ek', 'mso', 'o']
AD = [f'{b}-{t}' for t in 'rl' for b in NOK]          # 12 nokta: once sag 6, sonra sol 6
DEN = sorted(R, key=lambda d: int(d[5:]))
X = np.array([[LM[d]['P'][a] for a in AD] for d in DEN])   # (393, 12, 3)
n, k, m = X.shape
out = {}

# ---- 26-37 koordinatlar ----
with open(K + '/p26_37_landmark_koordinat.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['denek'] + [f'{a}_{e}' for a in AD for e in 'xyz'])
    for d, S in zip(DEN, X): w.writerow([d] + [round(v, 3) for v in S.ravel()])

# ---- 38 centroid ----
CS = np.sqrt(((X - X.mean(1, keepdims=True)) ** 2).sum((1, 2)))
kayitli = np.array([float(R[d]['centroid']) for d in DEN])
out['centroid_kayitli_ile_en_buyuk_fark'] = float(np.abs(CS - kayitli).max())

# ---- 39 GPA (standart: merkez, CS=1, ortalamaya dondurme, ortalama normalize) ----
def rot(A, B):                       # A'yi B'ye en iyi donduren (yansima yok)
    U, _, Vt = np.linalg.svd(A.T @ B)
    D = np.eye(3); D[2, 2] = np.sign(np.linalg.det(U @ Vt))
    return U @ D @ Vt
Z = X - X.mean(1, keepdims=True); Z = Z / CS[:, None, None]
M = Z[0].copy()
for it in range(200):
    Y = np.array([z @ rot(z, M) for z in Z])
    M2 = Y.mean(0); M2 /= np.sqrt((M2 ** 2).sum())
    M2 = M2 @ rot(M2, M)
    if np.abs(M2 - M).max() < 1e-12: break
    M = M2
Z = Y; out['gpa_tur'] = it + 1
# dogrulama: girdiyi rastgele dondurup ayni sonucu almak
rng = np.random.default_rng(20261221)
def rastgele_R():
    q, _ = np.linalg.qr(rng.normal(size=(3, 3))); return q * np.sign(np.linalg.det(q))
Xr = np.array([S @ rastgele_R() + rng.normal(size=3) * 50 for S in X])
Zr = Xr - Xr.mean(1, keepdims=True); Zr /= np.sqrt((Zr ** 2).sum((1, 2)))[:, None, None]
Mr = Zr[0].copy()
for _ in range(200):
    Yr = np.array([z @ rot(z, Mr) for z in Zr]); M3 = Yr.mean(0); M3 /= np.sqrt((M3 ** 2).sum()); M3 = M3 @ rot(M3, Mr)
    if np.abs(M3 - Mr).max() < 1e-12: break
    Mr = M3
Yr = np.array([y @ rot(Mr, M) for y in Yr])   # ortalamalari ayni yone getir
out['gpa_dondurme_degismezligi_en_buyuk_fark'] = float(np.abs(Yr - Z).max())
with open(K + '/p39_procrustes_koordinat.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['denek'] + [f'{a}_{e}' for a in AD for e in 'xyz'])
    for d, S in zip(DEN, Z): w.writerow([d] + [f'{v:.6f}' for v in S.ravel()])

# ---- 40-42 PCA ----
V = Z.reshape(n, -1); Vc = V - V.mean(0)
U_, s_, Wt = np.linalg.svd(Vc, full_matrices=False)
var = s_ ** 2 / (n - 1); pay = var / var.sum()
skor = Vc @ Wt[:3].T
out['PC_varyans_yuzde'] = [round(100 * p, 2) for p in pay[:6]]
out['PC1_3_toplam_yuzde'] = round(100 * pay[:3].sum(), 2)
out['PC_skor_CS_korelasyon'] = [round(float(stats.pearsonr(skor[:, j], CS)[0]), 3) for j in range(3)]
with open(K + '/p38_40_42_CS_PC.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['denek', 'centroid', 'PC1', 'PC2', 'PC3'])
    for d, c, sk in zip(DEN, CS, skor): w.writerow([d, round(c, 3)] + [f'{v:.6f}' for v in sk])
# en buyuk yuklemeler (PC1-3)
for j in range(3):
    L = Wt[j].reshape(k, m); nn = np.linalg.norm(L, axis=1)
    out[f'PC{j+1}_en_cok_oynayan_noktalar'] = [AD[i] for i in np.argsort(nn)[::-1][:4]]

# ---- 25 yonlu asimetri (indeksler) ----
AI = ['AI_OW', 'AI_OH', 'AI_derinlik', 'AI_hacim', 'AI_OI', 'AI_APalan', 'AI_APcevre']
tab = []
for a in AI:
    v = np.array([float(R[d][a]) for d in DEN])
    normal = stats.shapiro(v).pvalue >= 0.05
    p = stats.ttest_1samp(v, 0).pvalue if normal else stats.wilcoxon(v).pvalue
    anl = p < 0.05 / len(AI)
    tab.append({'indeks': a, 'ort': round(v.mean(), 3), 'ortanca': round(float(np.median(v)), 3),
                'sinama': 'tek orneklem t' if normal else 'Wilcoxon', 'p': float('%.3g' % p),
                'sag_buyuk_yuzde': round(100 * (v > 0).mean(), 1),
                'karar': ('yonlu asimetri (' + ('sag' if v.mean() > 0 else 'sol') + ' buyuk)') if anl else 'yonlu asimetri yok'})
out['p25_indeks'] = tab

# ---- 25 bicimde yonlu asimetri: yansitma + etiket degisimi, eslestirilmis permutasyon ----
ayna = {a: a[:-1] + ('l' if a[-1] == 'r' else 'r') for a in AD}
idx = [AD.index(ayna[a]) for a in AD]
Xm = X.copy(); Xm[:, :, 0] *= -1; Xm = Xm[:, idx, :]
def hizala(A):
    A = A - A.mean(1, keepdims=True); A = A / np.sqrt((A ** 2).sum((1, 2)))[:, None, None]
    return np.array([a @ rot(a, M) for a in A])
O_, A_ = hizala(X), hizala(Xm)
Dif = O_ - A_                                    # birey basina sag-sol bicim farki
def ist(D): return float(np.sqrt((D.mean(0) ** 2).sum()))
gozlenen = ist(Dif)
isaret = rng.choice([-1, 1], size=(10000, n))
perm = np.array([ist(Dif * s[:, None, None]) for s in isaret])
out['p25_bicim_DA_procrustes_mesafe'] = round(gozlenen, 5)
out['p25_bicim_DA_permutasyon_p'] = float((1 + (perm >= gozlenen).sum()) / (1 + len(perm)))
out['p25_bicim_birey_asimetri_ortanca'] = round(float(np.median(np.sqrt((Dif ** 2).sum((1, 2))))), 5)

json.dump(out, open(K + '/gm_25_43_ozet.json', 'w'), ensure_ascii=False, indent=1)
np.savez(K + '/gm_ara.npz', M=M, W=Wt[:3], sd=np.sqrt(var[:3]), AD=np.array(AD))
print(json.dumps(out, ensure_ascii=False, indent=1))
