# -*- coding: utf-8 -*-
"""0BW §2 — F atlasi: arastirmaci duzeltmelerinden, Frankfort cercevesine dondurulmus.
Tanimlar rimatlas.py (aci, r/r_ort) ve apeksatlas16.giris ile BIREBIR.
Kullanim:
  python3 atlas_F_kur.py sadakat         -> R=I ile hasta7-11'de kayitli rimatlas.json'u yeniden uretmeli
  python3 atlas_F_kur.py kur denek1 ...  -> out/ali/<d>.json (R) gerekir; out/rimatlas_F.json + out/apeks_atlas_F.json
"""
import sys, json, os
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
import numpy as np, params, landmark as L
import yontem_sinavi_yard as Y

ORD = ('d', 'mf', 'mso', 'fmo', 'ek', 'o')
AN = '/home/claude/an'


def egri_al(egri, S):                       # rimatlas.py'den birebir
    for k, v in egri.items():
        kl = k.lower()
        if kl == S or kl.endswith('_' + S) or kl.endswith(S) or ('_' + S + '_') in kl:
            a = np.asarray(v, float)
            if a.ndim == 2 and len(a) >= 10:
                return a
    return None


def rim_giris(lm, E, s):                    # rimatlas.py dongusunden birebir
    apex = np.asarray(lm['apex-' + s], float)
    c, n, u, v = L._duzlem_cerceve(E, apex)  # rimatlas.cerceve ile ayni tanim
    E2 = np.stack([(E - c) @ u, (E - c) @ v], 1)
    r_ort = float(np.linalg.norm(E2, axis=1).mean())
    out = {}
    sgn = 1.0 if s == 'r' else -1.0
    for b in ORD:
        P = np.asarray(lm[b + '-' + s], float)
        p2 = np.array([(P - c) @ u, (P - c) @ v])
        out[b] = (round(float(np.degrees(np.arctan2(sgn * p2[1], p2[0]))), 1), round(float(np.linalg.norm(p2) / r_ort), 3))
    return out


def apeks_giris(lm, E, s):                  # apeksatlas16.giris birebir
    apeks = np.asarray(lm['apex-' + s], float)
    c, n, u, v = L._duzlem_cerceve(E, apeks)
    d = apeks - c
    sgn = 1.0 if s == 'r' else -1.0
    return dict(t=round(float(-(d @ n)), 3), dik=round(float(d @ u), 3), yan=round(float(sgn * (d @ v)), 3))


def frankfort_R(ali, eksen='po'):
    """ali: RAS noktalar. Doner R (satirlar = yeni eksenler x,y,z).
    eksen='po' (varsayilan, 0BW): x porion ciftinden. eksen='or' (0BY): x orbitale ciftinden,
    z (ROr, LOr, Po-orta) duzleminin normali -- porionlardan biri dikey olarak yanlissa cerceve yuvarlanmasin diye."""
    if eksen == 'or':
        or_r, or_l = np.asarray(ali['ROr'], float), np.asarray(ali['LOr'], float)
        pom = (np.asarray(ali['RPo'], float) + np.asarray(ali['LPo'], float)) / 2
        z = np.cross(or_l - or_r, pom - or_r); z /= np.linalg.norm(z)
        if z[2] < 0:
            z = -z
        x = or_r - or_l; x = x - (x @ z) * z; x /= np.linalg.norm(x)
        return np.vstack([x, np.cross(z, x), z])
    po_r, po_l = np.asarray(ali['RPo']), np.asarray(ali['LPo'])
    orm = (np.asarray(ali['ROr']) + np.asarray(ali['LOr'])) / 2
    z = np.cross(po_l - po_r, orm - po_r); z /= np.linalg.norm(z)
    if z[2] < 0:
        z = -z
    # RAS'ta +x hastanin SAGI: x = Po-R - Po-L. (2026-11-28 22:5x duzeltme: Po-L - Po-R kafayi z etrafinda
    # 180 derece ceviriyordu -> R ~ diag(-1,-1,1); denek15'te MSP 9,8 mm ve NICP 49 mm oynama ile yakalandi.)
    x = po_r - po_l; x = x - (x @ z) * z; x /= np.linalg.norm(x)
    y = np.cross(z, x)
    return np.vstack([x, y, z])


def dondur(lm, E, R):
    return ({k: R @ np.asarray(v, float) for k, v in lm.items()},
            {k: (np.asarray(v, float) @ R.T) for k, v in E.items()})


if __name__ == '__main__':
    if sys.argv[1] == 'sadakat':
        ref = json.load(open(AN + '/out/rimatlas.json'))['olgu']
        OLG = [('hasta7', '/home/claude/h7/ham/ölçüm1'), ('hasta8', '/home/claude/h8m/ham/ölçüm2'),
               ('hasta9', '/home/claude/h9m/ham/ölçüm5'), ('hasta10', '/home/claude/h10m/ham/ölçüm4'),
               ('hasta11', '/home/claude/h11m3/ham/ölçüm3')]
        enb = 0.0
        for ad, F in OLG:
            lm, egri = params.load_scene(F)
            for a, b in (('fso-r', 'mso-r'), ('fso-l', 'mso-l')):
                if a in lm and b not in lm:
                    lm[b] = lm[a]
            for S, s in (('sag', 'r'), ('sol', 'l')):
                E = egri_al(egri, S)
                g = rim_giris({k: np.asarray(v, float) for k, v in lm.items()}, E, s)
                for b in ORD:
                    enb = max(enb, abs(g[b][0] - ref[ad + '_' + S][b][0]), abs(g[b][1] - ref[ad + '_' + S][b][1]))
        print('SADAKAT en buyuk fark (aci derece / r):', enb, 'GECTI' if enb < 1e-9 else 'KALDI')
    else:
        RA, AA = {}, {}
        for d in sys.argv[2:]:
            ali = json.load(open(AN + '/out/ali/%s.json' % d))
            if not ali.get('kapi_gecti'):
                print(d, 'ALI kapisi gecmedi, atlasa girmez'); continue
            R = frankfort_R(ali['ras'])
            lm, E = Y.ad_duzelt(*params.load_scene('/home/claude/egitim/' + d))
            lm, E = dondur(lm, E, R)
            for S, s in (('sag', 'r'), ('sol', 'l')):
                RA['%s_%s' % (d, S)] = rim_giris(lm, E[S], s)
                AA['%s_%s' % (d, S)] = apeks_giris(lm, E[S], s)
        ATL = {}
        for b in ORD:
            a = np.array([v[b][0] for v in RA.values()]); r = np.array([v[b][1] for v in RA.values()])
            if a.max() - a.min() > 180:
                a = np.where(a < 0, a + 360, a)
            ATL[b] = dict(aci=round(float(a.mean()), 1), aci_ss=round(float(a.std(ddof=1)), 1),
                          r=round(float(r.mean()), 3), r_ss=round(float(r.std(ddof=1)), 3), n=len(a))
        json.dump(dict(olgu=RA, atlas=ATL), open(AN + '/out/rimatlas_F.json', 'w'), ensure_ascii=False, indent=1)
        json.dump(AA, open(AN + '/out/apeks_atlas_F.json', 'w'), ensure_ascii=False, indent=1)
        print('F atlasi:', len(RA), 'orbita'); print(json.dumps(ATL))
        t = np.array([v['t'] for v in AA.values()]); print('apeks t ort %.2f SS %.2f' % (t.mean(), t.std(ddof=1)))
