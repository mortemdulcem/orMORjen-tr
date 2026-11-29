# -*- coding: utf-8 -*-
"""0BW §3: F kolu sinav kosucusu. Kullanim: python3 sinav_0BW.py denek9 denek15 ...
Her olgu: gecici DICOM ac -> calistir(ORBITA_HIZALA=out/ali/<d>.json, ORBITA_ATLAS_EK=_F) -> out/0BW/F/<d>.json
Gecici dosyalar GECICI_SIL=1 ise silinir ve kayda yazilir (onay: arastirmaci 2026-11-28 18:41 "1")."""
import sys, os, json, traceback, time
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
os.environ['ORBITA_ATLAS_EK'] = '_F'
import otomasyon2 as O
from sinav_0BV import ac, SP
from ali_kos import sil, disk_mb

CIK = os.environ.get('F_CIK', '/home/claude/an/out/0BW/F')   # kohort kosusu: F_CIK=out/kohortF (A sonuclari ayri yerde, silinmez)
os.makedirs(CIK, exist_ok=True)
for d in sys.argv[1:]:
    f = '%s/%s.json' % (CIK, d)
    if os.path.exists(f):
        continue
    if disk_mb() < 1200:
        print('DUR: disk az'); break
    R = dict(denek=d)
    if not os.path.exists('/home/claude/an/out/ali/%s.json' % d):
        print('SONUC', d, 'ALI_YOK', flush=True); continue
    _ali = json.load(open('/home/claude/an/out/ali/%s.json' % d))
    if not _ali.get('kapi_gecti'):      # on kayit §1.6: kapi gecmezse F uygulanmaz, A sonucu kullanilir
        R['durum'] = 'KAPI_A'; json.dump(R, open(f, 'w'), ensure_ascii=False, indent=1)
        print('SONUC', d, 'KAPI_A', flush=True); continue
    try:
        os.environ['ORBITA_HIZALA'] = '/home/claude/an/out/ali/%s.json' % d
        se = ac(d)
        rap = O.calistir(se, '%s_0BW_F' % d)
        R.update(durum='BITTI', hizalama=rap.get('hizalama'), olcum=rap['olcum'], mrk=rap.get('mrk_klasoru'),
                 red=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED'],
                 landmark=rap['landmark'].get('nokta'))
    except SystemExit as e:
        R['durum'] = str(e)
    except Exception as e:
        R['durum'] = 'HATA ' + repr(e); traceback.print_exc()
    json.dump(R, open(f, 'w'), ensure_ascii=False, indent=1, default=float)
    print('SONUC', d, R['durum'], (R.get('olcum') or {}).get('hacim_sag'), (R.get('olcum') or {}).get('hacim_sol'), flush=True)
    if os.environ.get('GECICI_SIL') == '1':
        for x in ('%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d)):
            sil(x)
