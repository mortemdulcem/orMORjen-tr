# -*- coding: utf-8 -*-
"""0CF §1-§2 — nnU-Net egitim verisi: BT kirpmasi (bul.orbita_bul merkezi, 130x110x90 mm) + arastirmaci etiketi.
Cikti: /home/claude/segml/Dataset501_Orbita/{imagesTr,labelsTr}, dataset.json, splits_final.json, manifest.json
Kimlik: yalniz piksel + geometri (NIfTI). Kaldigi yerden devam eder. Kullanim: python3 segml_hazirla.py [d1 d2 ...]"""
import sys, os, json, glob, hashlib
import numpy as np, SimpleITK as S
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
import bul, sinav_0BV as SB
from ali_kos import sil

OUT = '/home/claude/segml/Dataset501_Orbita'
os.makedirs(OUT + '/imagesTr', exist_ok=True); os.makedirs(OUT + '/labelsTr', exist_ok=True)
KUTU = np.array([150., 110., 90.])            # LR, AP, SI mm (0CF §2 + EK-1)
# EK-1: merkez = ALI orbitale orta noktasi + egitim etiketlerinden medyan ofset (RAS, mm; n=187)
OFSET_RAS = np.array([-0.3, -12.6, 18.7])
AYNI_KISI = {'hasta5': 'denek255', 'hasta7': 'denek245', 'hasta10': 'denek24', 'hasta11': 'denek50', 'denek251': 'denek249'}
MF = OUT + '/manifest.json'
M = json.load(open(MF)) if os.path.exists(MF) else {}


def kat(d):
    return int(hashlib.sha256(AYNI_KISI.get(d, d).encode()).hexdigest(), 16) % 5


def bt_oku(se):
    r = S.ImageSeriesReader(); ids = r.GetGDCMSeriesIDs(se)
    f = max((r.GetGDCMSeriesFileNames(se, i) for i in ids), key=len)
    r.SetFileNames(f); return r.Execute()


def isle(d):
    seg = glob.glob('/home/claude/egitim/%s/%s_Segmentation.seg.nrrd' % (d, d))
    if not seg:
        return dict(durum='etiket yok')
    img = bt_oku(SB.ac(d))
    a = S.GetArrayFromImage(img)                        # z,y,x
    ct = np.transpose(a, (2, 1, 0))
    sp = np.array(img.GetSpacing()); org = np.array(img.GetOrigin())
    assert np.allclose(img.GetDirection(), np.eye(3).ravel(), atol=1e-3), 'egik yon'
    rows = np.diag(sp)
    fa = '/home/claude/an/out/ali/%s.json' % d
    A = json.load(open(fa)) if os.path.exists(fa) else {}
    if A.get('kapi_gecti') and 'ROr' in A.get('ras', {}):
        m_ras = (np.array(A['ras']['ROr']) + np.array(A['ras']['LOr'])) / 2 + OFSET_RAS; kaynak = 'ALI'
    else:
        r = bul.orbita_bul(ct, rows, org)
        if r is None:
            return dict(durum='orbita bulunamadi')
        m_ras = (np.array(r['sag']['merkez']) + np.array(r['sol']['merkez'])) / 2; kaynak = 'orbita_bul'
    m_lps = m_ras * [-1, -1, 1]
    ijk = (m_lps - org) / sp
    yari = KUTU / 2 / sp
    lo = np.maximum(np.floor(ijk - yari).astype(int), 0)
    hi = np.minimum(np.ceil(ijk + yari).astype(int), np.array(img.GetSize()))
    kir = S.RegionOfInterest(img, [int(x) for x in hi - lo], [int(x) for x in lo])
    L = S.ReadImage(seg[0])
    if L.GetNumberOfComponentsPerPixel() > 1:
        raise RuntimeError('cok katmanli seg')
    Lt = S.Resample(L, img, S.Transform(), S.sitkNearestNeighbor, 0, S.sitkUInt8)   # tam BT izgarasi
    tam = int((S.GetArrayFromImage(Lt) > 0).sum())
    Lk = S.RegionOfInterest(Lt, [int(x) for x in hi - lo], [int(x) for x in lo])
    Lk = S.Cast(Lk > 0, S.sitkUInt8)                    # EK-2: tek etiket (nnU-Net ayna artirimi sag/sol karistirir)
    ic = int((S.GetArrayFromImage(Lk) > 0).sum())
    kod = 'ORB_%03d' % int(d[5:])
    S.WriteImage(S.Cast(kir, S.sitkInt16), '%s/imagesTr/%s_0000.nii.gz' % (OUT, kod), True)
    S.WriteImage(Lk, '%s/labelsTr/%s.nii.gz' % (OUT, kod), True)
    return dict(durum='TAMAM', kod=kod, merkez_kaynak=kaynak, kat=kat(d), boyut=list(kir.GetSize()), spacing=[round(float(x), 4) for x in sp],
                etiket_voksel=tam, kutu_ici=ic, tasan_oran=round(1 - ic / max(tam, 1), 5),
                etiket_degerleri=sorted(int(x) for x in np.unique(S.GetArrayFromImage(Lk))))


if __name__ == '__main__':
    L_ = sys.argv[1:] or ['denek%d' % i for i in list(range(1, 101)) + list(range(201, 301))]
    for d in L_:
        if M.get(d, {}).get('durum') == 'TAMAM':
            continue
        try:
            M[d] = isle(d)
        except Exception as e:
            M[d] = dict(durum='HATA ' + repr(e)[:200])
        finally:
            for x in ('x_', 'r_'):
                sil(SB.SP + '/' + x + d)
        json.dump(M, open(MF, 'w'), indent=1)
        print(d, M[d].get('durum'), M[d].get('boyut'), M[d].get('tasan_oran'), flush=True)
