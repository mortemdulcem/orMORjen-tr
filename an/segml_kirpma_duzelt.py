# -*- coding: utf-8 -*-
"""2026-12-15: kirpma tasmasi onarimi (ORB_257, ORB_267). segml_hazirla.py ile ayni kutu (150x110x90 mm),
yalniz MERKEZ = arastirmaci etiketinin sinir kutusu merkezi (ALI/orbita_bul merkezi bu iki olguda orbitayi kacirdi).
Etiket ve BT arastirmacinin duzeltme paketinden (ayni izgara). Esik: tasan_oran <= 0.001 olmazsa yazmaz."""
import sys, json, numpy as np, SimpleITK as S
KUTU = np.array([150., 110., 90.])
OUT = '/home/claude/segml_duzelt'
P = {'denek257': ('/home/claude/w_kirp/x/denek257_slicer düzeltme/denek257_CT.nrrd', '/home/claude/w_kirp/x/denek257_slicer düzeltme/denek257_Segmentation.seg.nrrd'),
     'denek267': ('/home/claude/w_kirp/x/denek267_slicer düzeltme/4 1.25MM BONE.nrrd', '/home/claude/w_kirp/x/denek267_slicer düzeltme/denek267_Segmentation.seg.nrrd')}
R = {}
for d, (fc, fs) in P.items():
    img = S.ReadImage(fc); sp = np.array(img.GetSpacing())
    L = S.ReadImage(fs)
    Lt = S.Cast(S.Resample(L, img, S.Transform(), S.sitkNearestNeighbor, 0, S.sitkUInt8) > 0, S.sitkUInt8)
    a = S.GetArrayFromImage(Lt)                       # z,y,x
    zz, yy, xx = np.nonzero(a); tam = len(zz)
    c = np.array([(xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2, (zz.min() + zz.max()) / 2])   # i,j,k
    yari = KUTU / 2 / sp
    lo = np.maximum(np.floor(c - yari).astype(int), 0)
    hi = np.minimum(np.ceil(c + yari).astype(int), np.array(img.GetSize()))
    kir = S.RegionOfInterest(img, [int(x) for x in hi - lo], [int(x) for x in lo])
    Lk = S.RegionOfInterest(Lt, [int(x) for x in hi - lo], [int(x) for x in lo])
    ic = int((S.GetArrayFromImage(Lk) > 0).sum()); tasan = 1 - ic / tam
    kod = 'ORB_%03d' % int(d[5:])
    R[d] = dict(durum='TAMAM', kod=kod, merkez_kaynak='etiket_kutusu_merkezi (2026-12-15 onarim)', boyut=list(kir.GetSize()),
                spacing=[round(float(x), 4) for x in sp], etiket_voksel=tam, kutu_ici=ic, tasan_oran=round(tasan, 5),
                etiket_degerleri=sorted(int(x) for x in np.unique(S.GetArrayFromImage(Lk))))
    print(d, R[d])
    assert tasan <= 0.001, d
    S.WriteImage(S.Cast(kir, S.sitkInt16), '%s/imagesTr/%s_0000.nii.gz' % (OUT, kod), True)
    S.WriteImage(Lk, '%s/labelsTr/%s.nii.gz' % (OUT, kod), True)
json.dump(R, open(OUT + '/onarim_manifest.json', 'w'), indent=1)
