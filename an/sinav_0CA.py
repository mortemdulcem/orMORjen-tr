# -*- coding: utf-8 -*-
"""0CA sinavi: ALI iki gecis (B kolu). Kullanim: python3 sinav_0CA.py kos denek6 ...  |  python3 sinav_0CA.py degerlendir
Her olgu: ali_iki_gecis.py (out/ali2/<d>.json) -> 2. gecis kapisi gecerse F + kural Y -> out/0CA/B/<d>.json; gecmezse KAPI_A."""
import sys, os, json, subprocess
import numpy as np
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
AN = '/home/claude/an'; REPO = '/home/claude/ormorjen-tr/kohort'; CIK = AN + '/out/0CA/B'
KUME = ('denek6 denek9 denek10 denek11 denek20 denek21 denek22 denek23 denek24 denek25 denek27 denek31 denek36 denek42 '
        'denek45 denek46 denek50 denek53 denek57 denek59 denek60 denek61 denek63 denek65 denek66 denek72 denek74 denek76 '
        'denek77 denek81 denek82 denek83 denek88 denek91 denek92 denek94 denek100 denek237 denek239 denek253 denek262 '
        'denek265 denek267 denek269 denek270').split()


def kos(d):
    f = '%s/%s.json' % (CIK, d)
    if os.path.exists(f):
        return
    os.makedirs(CIK, exist_ok=True)
    os.environ['ORBITA_ATLAS_EK'] = '_F'
    a2 = '%s/out/ali2/%s.json' % (AN, d)
    if not os.path.exists(a2):
        subprocess.run([sys.executable, '-u', AN + '/ali_iki_gecis.py', d], cwd=AN, env=dict(os.environ), timeout=2400)
    R = dict(denek=d)
    if not os.path.exists(a2):
        R.update(durum='ALI2_HATA'); json.dump(R, open(f, 'w'), indent=1); print('SONUC', d, 'ALI2_HATA', flush=True); return
    J = json.load(open(a2)); R['ali2'] = {k: J.get(k) for k in ('on_hiza_cifti', 'gecis1', 'gecis2', 'oynama_mm')}
    if not J['gecis2'].get('kapi_gecti'):
        R.update(durum='KAPI_A'); json.dump(R, open(f, 'w'), indent=1, default=float); print('SONUC', d, 'KAPI_A', flush=True); return
    H = '%s/out/ali2/%s_hizala.json' % (AN, d)
    JH = dict(J); JH.update(J['gecis2']); json.dump(JH, open(H, 'w'), indent=1)
    import otomasyon2 as O, atlas_F_kur as F
    from sinav_0BV import ac
    from sinav_0BY import rim_roll
    os.environ['ORBITA_HIZALA'] = H
    a = JH['ras']; v = F.frankfort_R(a) @ (np.array(a['ROr']) - a['LOr']); th = float(np.degrees(np.arctan2(v[2], v[0])))
    kol = {}
    for e in (['po', 'or'] if abs(th) > 5 else ['po']):
        os.environ['ORBITA_EKSEN'] = e
        try:
            rap = O.calistir(ac(d), '%s_0CA_%s' % (d, e.upper()))
            kol[e] = dict(durum='BITTI', olcum=rap['olcum'], mrk=rap['mrk_klasoru'], hizalama=rap['hizalama'],
                          red=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED'])
            kol[e]['rho'] = rim_roll(kol[e]['mrk'])
        except SystemExit as x:
            kol[e] = dict(durum='DURDU ' + str(x), rho=float('inf'))
        except Exception as x:
            kol[e] = dict(durum='HATA ' + repr(x), rho=float('inf'))
    sec = 'or' if 'or' in kol and abs(kol['or']['rho']) < abs(kol['po']['rho']) - 1 else 'po'
    R.update(durum=kol[sec]['durum'], theta_or=th, secim=sec, olcum=kol[sec].get('olcum'), red=kol[sec].get('red'),
             mrk=kol[sec].get('mrk'), hizalama=kol[sec].get('hizalama'), rho={e: k['rho'] for e, k in kol.items()})
    json.dump(R, open(f, 'w'), ensure_ascii=False, indent=1, default=float)
    print('SONUC', d, R['durum'], sec, (R.get('olcum') or {}).get('hacim_sag'), (R.get('olcum') or {}).get('hacim_sol'), flush=True)


def degerlendir():
    import csv
    from sinav_0BY import _Analiz
    Z = _Analiz()
    K98 = {r['denek']: r for r in csv.DictReader(open(REPO + '/kohort_98.csv', encoding='utf-8'))}

    def A_al(d):
        f = '%s/out/erkekA/%s_OLCUM.json' % (AN, d)
        if int(d[5:]) < 200 and os.path.exists(f):
            return json.load(open(f))['olcum']
        return K98.get(d)
    S = {}
    for d in KUME:
        G = json.load(open('%s/elle_duzeltme/%s_ELLE_OLCUM.json' % (REPO, d)))['olcum']
        B = json.load(open('%s/%s.json' % (CIK, d)))
        Bo = B.get('olcum') if B.get('durum') == 'BITTI' else A_al(d)
        hA, hB = Z.hatalar(A_al(d), G), Z.hatalar(Bo, G)
        S[d] = dict(B_durum=B.get('durum'), kapi2=B.get('durum') not in ('KAPI_A', 'ALI2_HATA'), hA=hA, hB=hB, felA=Z.felaket(hA), felB=Z.felaket(hB))

    def ozet(kume):
        ort = [d for d in kume if S[d]['hA'] and S[d]['hB']]; oran = {}
        for m in Z.OLC:
            a = [S[d]['hA'][m] for d in ort if S[d]['hA'][m] is not None and S[d]['hB'][m] is not None]
            b = [S[d]['hB'][m] for d in ort if S[d]['hA'][m] is not None and S[d]['hB'][m] is not None]
            oran[m] = dict(MAE_A=round(float(np.mean(a)), 3), MAE_B=round(float(np.mean(b)), 3), oran=round(float(np.mean(b) / np.mean(a)), 3), n=len(a))
        gm = float(np.exp(np.mean([np.log(v['oran']) for v in oran.values()])))
        return dict(oran=oran, geo=round(gm, 3), felA=sum(S[d]['felA'] for d in kume), felB=sum(S[d]['felB'] for d in kume))
    T = ozet(KUME); T2 = ozet([d for d in KUME if d not in ('denek262', 'denek267')])
    rng = np.random.default_rng(0); bs = []
    for _ in range(2000):
        k = list(rng.choice(KUME, len(KUME)))
        try:
            bs.append(ozet(k)['geo'])
        except Exception:
            pass
    k2 = sum(S[d]['kapi2'] for d in KUME)
    R = dict(tum=T, haric_262_267=T2, geo_GA95=[round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
             kapi2_gecen=k2, Ö1=T['geo'] < 1.0, Ö2=T['felB'] <= T['felA'], Ö3=k2 >= 23, olgu=S)
    R['karar'] = 'B BENIMSENIR' if (R['Ö1'] and R['Ö2'] and R['Ö3']) else 'B GIRMEZ'
    json.dump(R, open(AN + '/out/0CA/sonuc.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print(json.dumps({k: v for k, v in R.items() if k != 'olgu'}, ensure_ascii=False, indent=1, default=float))


if __name__ == '__main__':
    if sys.argv[1] == 'kos':
        from sinav_0BV import SP
        from ali_kos import sil
        for d in sys.argv[2:]:
            kos(d)
            if os.environ.get('GECICI_SIL') == '1':
                for x in ('%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d), '%s/ali2_%s' % (SP, d)):
                    sil(x)
    else:
        degerlendir()
