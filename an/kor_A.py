# -*- coding: utf-8 -*-
"""Kapidan gecmeyen YENI olgu icin A (hizalamasiz donmus hat) olcumu. out/kohortY/<d>.json'a secim=A, durum, olcum, mrk yazar.
Kullanim: python3 kor_A.py denek107"""
import sys, os, json
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
for k in ('ORBITA_HIZALA', 'ORBITA_EKSEN', 'ORBITA_ATLAS_EK'):
    os.environ.pop(k, None)
import otomasyon2 as O
from sinav_0BV import ac
for d in sys.argv[1:]:
    fy = '/home/claude/an/out/kohortY/%s.json' % d
    Y = json.load(open(fy))
    assert Y.get('secim') == 'A'
    try:
        rap = O.calistir(ac(d), '%s_A' % d)
        Y.update(durum='BITTI', olcum=rap['olcum'], mrk=rap.get('mrk_klasoru'), hizalama=None,
                 red=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED'])
    except SystemExit as e:
        Y['durum'] = 'DURDU ' + str(e)
    except Exception as e:
        Y['durum'] = 'HATA ' + repr(e)
    json.dump(Y, open(fy, 'w'), ensure_ascii=False, indent=1, default=float)
    print('SONUC', d, Y['durum'], (Y.get('olcum') or {}).get('hacim_sag'), (Y.get('olcum') or {}).get('hacim_sol'), flush=True)
