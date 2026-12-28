# -*- coding: utf-8 -*-
"""0CF §1-§2 + EK-1/EK-3 — KOR SINAV girdisi: arastirmaci segmentasyonu olan kor denekler (kor_elle/denek3xx).
Egitimle AYNI kirpma kurali: merkez = ALI orbitale orta noktasi + OFSET_RAS (ALI kapisi gectiyse), yoksa bul.orbita_bul.
Kutu 150x110x90 mm. Model bu asamada YOK; yalniz girdi hazirlanir.
Cikti: /home/claude/segml_kor/imagesTs/ORB_<n>_0000.nii.gz (kirpilmis BT), labelsRef/ORB_<n>.nii.gz (ayni izgarada
arastirmaci etiketi; sag=1 sol=2 korunur, degerlendirme icin), manifest_kor.json (tam etiket hacmi, tasan oran, merkez kaynagi).
Kimlik: yalniz piksel + geometri. Gecici acilmis DICOM ve ALI kopyalari islem sonunda silinir (ozgun RAR yerinde; kayit 0BW_gecici_silme.log).
Kullanim: python3 segml_kor_hazirla.py [denek...]"""
import sys, os, json, glob, subprocess, time
import numpy as np, SimpleITK as S
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
import bul
from sinav_0BV import ac, SP
from ali_kos import sil, disk_mb

KOR = os.environ.get('KOR_ELLE', '/home/claude/kor_elle')
OUT = os.environ.get('KOR_OUT', '/home/claude/segml_kor')
for k in ('imagesTs', 'labelsRef'):
    os.makedirs(OUT + '/' + k, exist_ok=True)
KUTU = np.array([150., 110., 90.])
OFSET_RAS = np.array([-0.3, -12.6, 18.7])
MF = OUT + '/manifest_kor.json'
M = json.load(open(MF)) if os.path.exists(MF) else {}


def ali(d):
    fa = '/home/claude/an/out/ali/%s.json' % d
    if not os.path.exists(fa) and os.environ.get('ALI_COKTU_YEDEK') == '1':
        return {'altyapi': 'ALI kosamadi (bellek; iki denemede coktu)'}
    if not os.path.exists(fa):
        subprocess.run([sys.executable, '/home/claude/an/ali_kos.py', d], capture_output=True, timeout=1800)
    if not os.path.exists(fa):
        # ALI cokmesi (or. bellek) KAPI BASARISIZLIGI DEGILDIR (ali_kos notu): yedege gecilmez, olgu sonra yeniden denenir
        if os.environ.get('ALI_COKTU_YEDEK') == '1':   # tekrar tekrar bellekten coken olgu: altyapi kusuru, yedek merkez, ayrica kaydedilir
            return {'altyapi': 'ALI kosamadi (bellek)'}
        raise RuntimeError('ALI json yok (coktu)')
    return json.load(open(fa))


def isle(d):
    seg = glob.glob('%s/%s/%s_Segmentation.seg.nrrd' % (KOR, d, d)) or glob.glob('%s/%s/*Segmentation.seg.nrrd' % (KOR, d))
    if not seg:
        return dict(durum='etiket yok')
    A = ali(d)
    se = ac(d)
    r = S.ImageSeriesReader(); r.SetFileNames(r.GetGDCMSeriesFileNames(se)); img = r.Execute()
    assert np.allclose(img.GetDirection(), np.eye(3).ravel(), atol=1e-3), 'egik yon'
    sp = np.array(img.GetSpacing()); org = np.array(img.GetOrigin())
    if A.get('kapi_gecti') and 'ROr' in A.get('ras', {}):
        m_ras = (np.array(A['ras']['ROr']) + np.array(A['ras']['LOr'])) / 2 + OFSET_RAS; kaynak = 'ALI'
        m2 = None
    else:
        kaynak = 'orbita_bul'
    ct = np.transpose(S.GetArrayFromImage(img), (2, 1, 0))
    rb = bul.orbita_bul(ct, np.diag(sp), org)            # EK-3 yedek kurali icin her zaman hesaplanir
    m2 = None if rb is None else (np.array(rb['sag']['merkez']) + np.array(rb['sol']['merkez'])) / 2
    del ct
    if kaynak == 'ALI':
        ijk0 = (m_ras * [-1, -1, 1] - org) / sp
        if np.any(ijk0 < 0) or np.any(ijk0 >= np.array(img.GetSize())):
            kaynak = 'orbita_bul (ALI merkezi BT alaninin disinda)'   # denek389: ALI noktalari bu serinin alaninda degil
    if kaynak.startswith('orbita_bul'):
        if m2 is None:
            return dict(durum='orbita bulunamadi')
        m_ras = m2
    L = S.ReadImage(seg[0])
    if L.GetNumberOfComponentsPerPixel() > 1:
        raise RuntimeError('cok katmanli seg')
    Lt = S.Resample(L, img, S.Transform(), S.sitkNearestNeighbor, 0, S.sitkUInt8)
    La = S.GetArrayFromImage(Lt)
    vox = float(np.prod(sp))
    tam = {'sag': int((La == 1).sum()), 'sol': int((La == 2).sum())}

    def kirp(mras, ek):
        ijk = (mras * [-1, -1, 1] - org) / sp
        yari = KUTU / 2 / sp
        lo = np.maximum(np.floor(ijk - yari).astype(int), 0)
        hi = np.minimum(np.ceil(ijk + yari).astype(int), np.array(img.GetSize()))
        sz, ix = [int(x) for x in hi - lo], [int(x) for x in lo]
        kod = 'ORB_%03d%s' % (int(d[5:]), ek)
        S.WriteImage(S.Cast(S.RegionOfInterest(img, sz, ix), S.sitkInt16), '%s/imagesTs/%s_0000.nii.gz' % (OUT, kod), True)
        Lk = S.RegionOfInterest(Lt, sz, ix)
        S.WriteImage(Lk, '%s/labelsRef/%s.nii.gz' % (OUT, kod), True)
        a = S.GetArrayFromImage(Lk)
        return kod, {'sag': int((a == 1).sum()), 'sol': int((a == 2).sum())}

    kod, ic = kirp(m_ras, '')
    R = dict(durum='TAMAM', kod=kod, merkez_kaynak=kaynak, spacing=[round(float(x), 4) for x in sp], voksel_mm3=round(vox, 5),
             ref_hacim_cm3={k: round(v * vox / 1000, 3) for k, v in tam.items()},
             tasan_oran={k: round(1 - ic[k] / max(tam[k], 1), 5) for k in tam},
             ali_kapi=bool(A.get('kapi_gecti')), ali_biporion=A.get('biporion'), altyapi=A.get('altyapi'))
    # EK-3 yedek kutu: model ALI kutusunda < 10 cm3 bulursa orbita_bul merkezli kutu kullanilir. Onceden hazirlanir.
    if kaynak == 'ALI' and m2 is not None:  # yedek kutu
        R['yedek_kod'] = kirp(m2, 'b')[0]
    return R


if __name__ == '__main__':
    L_ = sys.argv[1:] or sorted(os.listdir(KOR), key=lambda x: int(x[5:]))
    for d in L_:
        if M.get(d, {}).get('durum') == 'TAMAM':
            continue
        if disk_mb() < 3000:
            print('DUR: disk az (%.0f MB)' % disk_mb(), flush=True); break
        t0 = time.time()
        try:
            M[d] = isle(d)
        except Exception as e:
            M[d] = dict(durum='HATA ' + repr(e)[:200])
        finally:
            for x in ('ali_', 'x_', 'r_'):
                sil(SP + '/' + x + d)
        M[d]['sure_sn'] = round(time.time() - t0)
        json.dump(M, open(MF, 'w'), indent=1)
        print(d, M[d].get('durum'), M[d].get('merkez_kaynak'), M[d].get('tasan_oran'), M[d]['sure_sn'], 'sn', flush=True)
    print('BITTI', flush=True)
