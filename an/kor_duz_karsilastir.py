# -*- coding: utf-8 -*-
"""On kayit: kohort/kor_test/elle/ON_KAYIT_kor_duzeltme_101_120.md — tanimlayici karsilastirma."""
import json, glob, os, sys, csv
import numpy as np
from scipy.spatial import cKDTree
R = '/home/claude/ormorjen-tr/kohort/kor_test'
NOK = ['mso', 'fmo', 'ek', 'o', 'd', 'mf', 'apex']
PAR = ['hacim_sag', 'hacim_sol', 'OW_sag', 'OW_sol', 'OH_sag', 'OH_sol', 'IOD_d', 'IOD_mf', 'BOW_ek', 'BOW_fmo',
       'APalan_sag', 'APalan_sol', 'derinlik_sag', 'derinlik_sol']
def oku(f):
    j = json.load(open(f)); cp = j['markups'][0]['controlPoints']
    return np.array([c['position'] for c in cp], float)
def lm(kl):
    out = {}
    for f in glob.glob(kl + '/*.mrk.json'):
        b = os.path.basename(f)[:-9].replace('OTO_', '').replace('apeks', 'apex')
        out[b] = oku(f)
    return out
satirlar = []
A0, A1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (101, 120)
for n in range(A0, A1 + 1):
    d = 'denek%d' % n
    K = json.load(open(R + '/elle/%s_KONTROL.json' % d)) if os.path.exists(R + '/elle/%s_KONTROL.json' % d) else {}
    if not (K.get('bt_dicom_ozdes') or K.get('bt_kontrol') == 'DICOM_YOK'):
        satirlar.append({'denek': d, 'durum': 'BT yok/farkli'}); continue
    oto = json.load(open(R + '/%s.json' % d)); E = lm(R + '/elle/landmark/' + d)
    OD = '/home/claude/veri_disk/otomatik_landmark/%s_Y_OZGUN_CERCEVE' % d   # teslim edilen (ozgun cerceve) noktalar
    if oto.get('durum') != 'BITTI' or not os.path.isdir(OD):
        satirlar.append({'denek': d, 'durum': 'otomatik olcum yok: ' + str(oto.get('durum'))}); continue
    O = lm(OD)
    s = {'denek': d, 'oto_yontem': oto['secim'], 'durum': 'TAMAM', 'bt_kontrol': 'DICOM_OZDES' if K.get('bt_dicom_ozdes') else 'DICOM_YOK'}
    for b in NOK:
        for t in 'rl':
            k = '%s-%s' % (b, t)
            s['lm_' + k] = round(float(np.linalg.norm(O[k][0] - E[k][0])), 2) if k in O and k in E else None
    for S in ('sag', 'sol'):
        k = 'rim_' + S
        if k in O and k in E:
            a, b_ = O[k], E[k]
            s['rim_' + S] = round(float((cKDTree(b_).query(a)[0].mean() + cKDTree(a).query(b_)[0].mean()) / 2), 2)
    eo = json.load(open(R + '/elle/%s_ELLE_OLCUM.json' % d))
    s['elle_red'] = ';'.join(u['kapi'] + ':' + u.get('taraf', u.get('olcu', '')) for u in eo['denetim']['uyari'] if u['sonuc'] == 'RED')
    s['maske'] = eo.get('maske_kaynak', '')[:40]
    for p in PAR:
        try: s['fark_' + p] = round(float(oto['olcum'][p]) - float(eo['olcum'][p]), 2)
        except Exception: s['fark_' + p] = None
        s['elle_' + p] = eo['olcum'].get(p)
    satirlar.append(s)
keys = sorted({k for s in satirlar for k in s}, key=lambda k: (k != 'denek', k))
with open(R + '/elle/karsilastirma_%d_%d.csv' % (A0, A1), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(satirlar)
T = [s for s in satirlar if s['durum'] == 'TAMAM']
print(len(T), 'olgu karsilastirildi;', [s['denek'] + ':' + s['durum'] for s in satirlar if s['durum'] != 'TAMAM'])
for k in ['lm_%s-%s' % (b, t) for b in NOK for t in 'rl'] + ['rim_sag', 'rim_sol'] + ['fark_' + p for p in PAR]:
    v = [(s[k], s['denek']) for s in T if s.get(k) is not None]
    if not v: continue
    a = np.array([x for x, _ in v]); w_ = max(v, key=lambda x: abs(x[0]))
    print('%-16s n=%2d medyan %6.2f ort %6.2f ort|.| %5.2f  en kotu %7.2f (%s)' % (k, len(a), np.median(a), a.mean(), np.abs(a).mean(), w_[0], w_[1]))
