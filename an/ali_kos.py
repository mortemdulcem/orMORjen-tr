# -*- coding: utf-8 -*-
"""0BW: ALI ile RPo LPo ROr LOr. Kullanim: python3 ali_kos.py denek1 denek2 ...
Cikti out/ali/<denek>.json: ras noktalar, biporion, Frankfort-tarayici acisi, kapi.
Gecici acilmis DICOM/NRRD yalniz GECICI_SIL=1 ise silinir ve silme kaydina yazilir (0BU)."""
import sys, os, json, glob, subprocess, shutil, time, hashlib
import numpy as np
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
from sinav_0BV import ac, SP
import atlas_F_kur as F

AG = '/home/claude/gelen/ali_zip/ALI_CBCT-main/src/AGENT'
MOD = '/home/claude/ali/models'
CIK = '/home/claude/an/out/ali'
LOG = '/home/claude/ormorjen-tr/kohort/silme_kaydi/0BW_gecici_silme.log'
ONAY = os.environ.get('SILME_ONAY', '')
# 0AV (arastirmaci onayi 2026-11-10): biporion bandi 89,91-121,79 mm (Howells + ASO +-15). 0Z'nin 97,3-114,4 bandi IPTAL.
# 2026-11-30 duzeltme: 0BW'den beri kod yanlislikla iptal edilmis 0Z bandini kullaniyordu.
BANT = (89.91, 121.79)


def disk_mb():
    st = os.statvfs('/home/claude'); return st.f_bavail * st.f_frsize / 1e6


def sil(d):
    if not os.path.exists(d):
        return
    s = sum(os.path.getsize(f) for f in glob.glob(d + '/**', recursive=True) if os.path.isfile(f))
    shutil.rmtree(d)
    with open(LOG, 'a') as f:
        f.write('%s %s boyut=%dB (gecici; ozgun RAR yerinde). Onay: %s\n' % (time.strftime('%F %T'), d, s, ONAY))


def main():
    os.makedirs(CIK, exist_ok=True)
    for d in sys.argv[1:]:
        if os.path.exists('%s/%s.json' % (CIK, d)):
            print('[atla]', d); continue
        if disk_mb() < 1500:   # 2026-12-05 arastirmaci onayiyla 2000->1500 ('Onayliyroum ucunu'). ALI gecici dosyasi tek olguda 1,4 GB olabiliyor (denek3, 2026-11-28)
            print('DUR: disk az (%.0f MB)' % disk_mb()); break
        t0 = time.time()
        try:
            se = ac(d)
            tek = '%s/ali_%s' % (SP, d); os.makedirs(tek, exist_ok=True)
            subprocess.run([sys.executable, '-I', '-c',
                            'import SimpleITK as s,sys; r=s.ImageSeriesReader(); r.SetFileNames(r.GetGDCMSeriesFileNames(sys.argv[1])); s.WriteImage(r.Execute(), sys.argv[2])',
                            se, '%s/%s_CT.nrrd' % (tek, d)], check=True)
            _p = subprocess.run([sys.executable, 'predict_landmarks.py', '--dir_scans', tek, '--dir_models', MOD,
                            '-lm', 'RPo', 'LPo', 'ROr', 'LOr', '--dir_temp', tek + '/t'],
                           cwd=AG, env=dict(os.environ, PYTHONPATH=AG), capture_output=True, timeout=1500)
            # 2026-12-06: ALI cokerse (or. disk dolup 0,3 mm yeniden ornekleme yazilamadi: denek188/192)
            # bu KAPI BASARISIZLIGI DEGILDIR; json yazilmaz, hata gorunur kalir.
            if _p.returncode != 0:
                raise RuntimeError('ALI coktu: ' + _p.stderr.decode(errors='replace')[-300:])
            P = {}
            for f in glob.glob(tek + '/*Pred*.mrk.json'):
                J = json.load(open(f))
                assert J['markups'][0].get('coordinateSystem', 'LPS') == 'LPS'
                for cp in J['markups'][0]['controlPoints']:
                    P[cp['label']] = [float(x) for x in np.array(cp['position']) * [-1, -1, 1]]   # LPS -> RAS
            R = dict(denek=d, ras=P, sure_sn=round(time.time() - t0))
            if all(k in P for k in ('RPo', 'LPo', 'ROr', 'LOr')):
                bip = float(np.linalg.norm(np.array(P['RPo']) - P['LPo']))
                Rm = F.frankfort_R(P)
                aci = float(np.degrees(np.arccos(abs(Rm[2, 2]))))
                R.update(biporion=round(bip, 2), frankfort_aci=round(aci, 2),
                         kapi_gecti=bool(BANT[0] <= bip <= BANT[1] and aci <= 30.0))
            else:
                R.update(kapi_gecti=False, eksik=True)
            json.dump(R, open('%s/%s.json' % (CIK, d), 'w'), indent=1)
            print(d, R.get('biporion'), R.get('frankfort_aci'), R.get('kapi_gecti'), R['sure_sn'], 'sn', flush=True)
        except Exception as e:
            print(d, 'HATA', repr(e), flush=True)
        if os.environ.get('GECICI_SIL') == '1':
            for x in ('%s/ali_%s' % (SP, d), '%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d)):
                sil(x)
    print('BITTI')


if __name__ == '__main__':
    main()
