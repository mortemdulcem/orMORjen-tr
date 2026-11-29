# -*- coding: utf-8 -*-
"""KESIF (on kayitsiz) — ALI iki gecis: 1. gecisin ORBITALE ciftiyle kafanin yuvarlanma/sapma (roll/yaw) egimi
duzeltilir (Or-R - Or-L ekseni +x'e en kucuk donmeyle), BT yeniden orneklenir, ALI 2. kez kosulur.
Noktalar ozgun RAS'a geri cevrilir; kapi (biporion 97,3-114,4 ve Frankfort <=30) 2. gecis noktalarina uygulanir.
Kullanim: python3 ali_iki_gecis.py denek262   -> out/ali2/<d>.json  (out/ali/ DEGISMEZ)
Bu betigin sonucu kohorta YAZILMAZ; kural on kayitla ve duzeltmeli olgularda sinanmadan hatta girmez."""
import sys, os, json, glob, subprocess, time
import numpy as np
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
from scipy import ndimage as ndi
import SimpleITK as sitk
import onisle
from sinav_0BV import ac, SP
from ali_kos import AG, MOD, sil
import atlas_F_kur as F

CIK = '/home/claude/an/out/ali2'


def R_or(ali, cift='Or'):
    """cift='Or' (denek262) ya da 'Po' (denek267: LOr 192 mm uzakta). Cift secimi: ogrenme bandinda olan cift
    (Po-Po 97,3-114,4; Or-Or atlas 32 olgu ort 72,5 SS 5,6 -> 57,9-84,2 araligi)."""
    a = np.asarray(ali['R' + cift], float) - np.asarray(ali['L' + cift], float); a /= np.linalg.norm(a)
    e = np.array([1.0, 0, 0]); v = np.cross(a, e); s = np.linalg.norm(v); c = a @ e
    if s < 1e-9:
        return np.eye(3)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + K + K @ K * ((1 - c) / s ** 2)          # R a = e


def yeniden(ct, sp, org, R):
    shp = np.array(ct.shape)
    ijk_k = np.array([[i, j, k] for i in (0, shp[0] - 1) for j in (0, shp[1] - 1) for k in (0, shp[2] - 1)], float)
    ras_k = (org + ijk_k * sp) * [-1, -1, 1]
    c = ras_k.mean(0)
    lps2 = (((ras_k - c) @ R.T + c)) * [-1, -1, 1]
    org2 = lps2.min(0); shp2 = np.ceil((lps2.max(0) - org2) / sp).astype(int) + 1
    out = np.empty(tuple(shp2), np.int16)
    ii, jj = np.meshgrid(np.arange(shp2[0]), np.arange(shp2[1]), indexing='ij')
    for k in range(shp2[2]):
        L2 = org2 + np.stack([ii, jj, np.full_like(ii, k)], -1) * sp
        ijk = (((((L2 * [-1, -1, 1]) - c) @ R + c) * [-1, -1, 1]) - org) / sp
        out[:, :, k] = ndi.map_coordinates(ct, [ijk[..., 0], ijk[..., 1], ijk[..., 2]], order=1, cval=-1024).astype(np.int16)
    m = out > -500                       # otomasyon2.hizala ile ayni kirpma: dolgu havasi atilir (denek267 disk dolmasi)
    if m.any():
        lo = [max(0, int(np.flatnonzero(m.any(axis=tuple(a for a in range(3) if a != b))).min()) - 10) for b in range(3)]
        hi = [min(shp2[b], int(np.flatnonzero(m.any(axis=tuple(a for a in range(3) if a != b))).max()) + 11) for b in range(3)]
        out = np.ascontiguousarray(out[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]); org2 = org2 + np.array(lo, float) * sp
    return out, org2, c


def ali(nrrd_dir):
    r = subprocess.run([sys.executable, 'predict_landmarks.py', '--dir_scans', nrrd_dir, '--dir_models', MOD,
                    '-lm', 'RPo', 'LPo', 'ROr', 'LOr', '--dir_temp', nrrd_dir + '/t'],
                   cwd=AG, env=dict(os.environ, PYTHONPATH=AG), capture_output=True, text=True, timeout=1500)
    if r.returncode != 0:
        print('ALI HATA', r.returncode, r.stderr[-1500:], flush=True)
    P = {}
    for f in glob.glob(nrrd_dir + '/*Pred*.mrk.json'):
        for cp in json.load(open(f))['markups'][0]['controlPoints']:
            P[cp['label']] = np.array(cp['position'], float) * [-1, -1, 1]
    return P


def kapi(P):
    bip = float(np.linalg.norm(P['RPo'] - P['LPo']))
    aci = float(np.degrees(np.arccos(abs(F.frankfort_R({k: list(v) for k, v in P.items()})[2, 2]))))
    return round(bip, 2), round(aci, 2), bool(97.3 <= bip <= 114.4 and aci <= 30.0)


if __name__ == '__main__':
    os.makedirs(CIK, exist_ok=True)
    for d in sys.argv[1:]:
        t0 = time.time()
        a1 = json.load(open('/home/claude/an/out/ali/%s.json' % d))
        _a = {k: np.array(v) for k, v in a1['ras'].items()}
        _po, _or = np.linalg.norm(_a['RPo'] - _a['LPo']), np.linalg.norm(_a['ROr'] - _a['LOr'])
        cift = os.environ.get('ALI2_CIFT') or ('Or' if 57.9 <= _or <= 84.2 else 'Po' if 97.3 <= _po <= 114.4 else 'Or')
        R = R_or(a1['ras'], cift)
        se = ac(d)
        hacim, bilgi = onisle.dicom_hacim(se)
        ct = np.transpose(hacim, (2, 1, 0)); del hacim
        org = np.array(bilgi['origin'], float)
        sp = np.array([bilgi['PixelSpacing'][0], bilgi['PixelSpacing'][1], bilgi['kesit_araligi']], float)
        out, org2, c = yeniden(ct, sp, org, R); del ct
        tek = '%s/ali2_%s' % (SP, d); os.makedirs(tek, exist_ok=True)
        im = sitk.GetImageFromArray(np.transpose(out, (2, 1, 0))); im.SetOrigin(tuple(org2)); im.SetSpacing(tuple(sp))
        sitk.WriteImage(im, '%s/%s_CT.nrrd' % (tek, d)); del out
        P2 = ali(tek)
        P = {k: (v - c) @ R + c for k, v in P2.items()}              # RAS' -> ozgun RAS
        R1 = dict(zip(('biporion', 'frankfort_aci', 'kapi_gecti'), kapi({k: np.array(v) for k, v in a1['ras'].items()})))
        R2 = dict(zip(('biporion', 'frankfort_aci', 'kapi_gecti'), kapi(P))) if len(P) == 4 else dict(kapi_gecti=False, eksik=True)
        J = dict(denek=d, kesif=True, on_hiza_cifti=cift, on_donme_derece=round(float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))), 2),
                 gecis1=R1, gecis2=R2, ras=({k: [float(x) for x in v] for k, v in P.items()}),
                 oynama_mm={k: round(float(np.linalg.norm(P[k] - np.array(a1['ras'][k]))), 2) for k in P},
                 sure_sn=round(time.time() - t0))
        json.dump(J, open('%s/%s.json' % (CIK, d), 'w'), indent=1)
        print(json.dumps({k: v for k, v in J.items() if k != 'ras'}), flush=True)
        if os.environ.get('GECICI_SIL') == '1':
            for x in (tek, '%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d)):
                sil(x)
