# -*- coding: utf-8 -*-
"""0CF §4 karsilastirma kolu: kor deneklerde (denek301-400) BUGUNKU otomatik hattin (0BY Y kurali; kapi gecmezse A)
maskesini yeniden uretir ve arastirmaci segmentasyonuna (kor_elle) karsi Dice + hacim hesaplar.
Sadakat: yeniden uretilen hat hacmi, kor test kaydindaki (kohort/kor_test/<d>.json olcum.hacim_*) hacimle karsilastirilir.
Hicbir esik/ayar turetilmez. Kullanim: python3 kor_hat_maske.py denek301 ...
Cikti: /home/claude/kor_hat_maske/<d>.json (+ <d>_hat.nrrd, 1=sag 2=sol)"""
import sys, os, json, glob, subprocess, ast
import numpy as np, SimpleITK as S
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
import onisle, params, rayseg, nrrd
from sinav_0BV import ac, SP
from ali_kos import sil, disk_mb

AN = '/home/claude/an'; OUT = '/home/claude/kor_hat_maske'; os.makedirs(OUT, exist_ok=True)
KOR = os.environ.get('KOR_ELLE', '/home/claude/kor_elle'); KT = '/home/claude/ormorjen-tr/kohort/kor_test'


def hat_kos(d):
    fy = '%s/out/kohortY/%s.json' % (AN, d)
    if not (os.path.exists(fy) and os.path.isdir(json.load(open(fy)).get('mrk') or '')):
        if os.path.exists(fy):
            os.rename(fy, fy + '.eski_mrk_yok')      # mrk klasoru kaybolmus eski kayit: yeniden kosulur, eskisi saklanir
        subprocess.run([sys.executable, '-u', AN + '/kohort_Y.py', d], cwd=AN, capture_output=True, timeout=3600)
        Y = json.load(open(fy))
        if Y['secim'] == 'A' and Y.get('durum') != 'BITTI':
            subprocess.run([sys.executable, '-u', AN + '/kor_A.py', d], cwd=AN, capture_output=True, timeout=3600)
    return json.load(open(fy))


def ozgun_cerceve(Y):
    """tam_olcum_paket.sh ile ayni: hizalanmis cercevedeki noktalar ozgun BT cercevesine geri cevrilir."""
    A = Y['secim'] == 'A'
    if not A:
        R = np.array(Y['hizalama']['R']); c = np.array(Y['hizalama']['merkez'])
    D = '%s/%s_ozgun_mrk' % (OUT, Y['denek']); os.makedirs(D, exist_ok=True)
    for f in sorted(glob.glob(Y['mrk'] + '/*.mrk.json')):
        M = json.load(open(f)); m = M['markups'][0]; assert m.get('coordinateSystem', 'LPS') == 'LPS'
        for cp in ([] if A else m['controlPoints']):
            ras = np.array(cp['position']) * [-1, -1, 1]; cp['position'] = list(((ras - c) @ R + c) * [-1, -1, 1])
        json.dump(M, open(D + '/' + os.path.basename(f), 'w'), indent=1)
    return D


def isle(d):
    Y = hat_kos(d)
    if Y.get('durum', 'BITTI') != 'BITTI' and Y['secim'] != 'A':
        return dict(durum='hat olcemedi: ' + str(Y.get('durum')))
    D = ozgun_cerceve(Y)
    hacim, bilgi = onisle.dicom_hacim(ac(d))
    ct = np.transpose(hacim, (2, 1, 0)); del hacim
    org = np.array(bilgi['origin'], float)
    rows = np.diag([bilgi['PixelSpacing'][0], bilgi['PixelSpacing'][1], bilgi['kesit_araligi']])
    vox = abs(float(np.linalg.det(rows)))
    lm, egri = params.load_scene(D)
    for Sd in ('sag', 'sol'):
        if Sd not in egri:
            egri[Sd] = egri[sorted(k for k in egri if k.endswith(Sd) or ('_%s_' % Sd) in k)[0]]
    M = {s: rayseg.kohort_maskesi(ct, rows, org, lm, s, rim_curve=np.asarray(egri[Sd], float))['maske']
         for s, Sd in (('r', 'sag'), ('l', 'sol'))}
    lab = np.zeros(ct.shape, np.uint8); lab[M['r']] = 1; lab[M['l'] & ~M['r']] = 2
    del ct
    nrrd.write('%s/%s_hat.nrrd' % (OUT, d), lab, {'space': 'left-posterior-superior', 'space directions': rows.tolist(),
                                                   'space origin': org.tolist(), 'encoding': 'gzip'})
    # arastirmaci segmentasyonu ayni izgaraya
    seg = (glob.glob('%s/%s/%s_Segmentation.seg.nrrd' % (KOR, d, d)) or glob.glob('%s/%s/*Segmentation.seg.nrrd' % (KOR, d)))[0]
    ref_img = S.GetImageFromArray(np.transpose(lab, (2, 1, 0)).astype(np.uint8))
    ref_img.SetOrigin(org.tolist()); ref_img.SetSpacing(np.diag(rows).tolist())
    Lt = S.Resample(S.ReadImage(seg), ref_img, S.Transform(), S.sitkNearestNeighbor, 0, S.sitkUInt8)
    r = np.transpose(S.GetArrayFromImage(Lt), (2, 1, 0))
    kayit = {}
    try:
        o = json.load(open('%s/%s.json' % (KT, d)))['olcum']; o = ast.literal_eval(o) if isinstance(o, str) else o
        kayit = {'sag': o.get('hacim_sag'), 'sol': o.get('hacim_sol')}
    except Exception:
        pass
    R = dict(durum='TAMAM', secim=Y['secim'])
    for t, kt in ((1, 'sag'), (2, 'sol')):
        a, b = lab == t, r == t
        R[kt] = dict(dice=round(float(2 * (a & b).sum() / max(a.sum() + b.sum(), 1)), 4), hat_cm3=round(float(a.sum() * vox / 1000), 3),
                     ref_cm3=round(float(b.sum() * vox / 1000), 3), kayitli_hat_cm3=kayit.get(kt))
    return R


if __name__ == '__main__':
    for d in sys.argv[1:]:
        f = '%s/%s.json' % (OUT, d)
        if os.path.exists(f) and json.load(open(f)).get('durum') == 'TAMAM':
            continue
        if disk_mb() < 3000:
            print('DUR: disk az', flush=True); break
        import time; t0 = time.time()
        try:
            R = isle(d)
        except Exception as e:
            R = dict(durum='HATA ' + repr(e)[:200])
        finally:
            for x in ('ali_', 'x_', 'r_'):
                sil(SP + '/' + x + d)
        R['sure_sn'] = round(time.time() - t0)
        json.dump(R, open(f, 'w'), indent=1)
        print(d, R.get('durum'), R.get('secim'), {k: R[k] for k in ('sag', 'sol') if k in R}, R['sure_sn'], 'sn', flush=True)
    print('BITTI', flush=True)
