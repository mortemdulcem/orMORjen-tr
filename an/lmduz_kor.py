# -*- coding: utf-8 -*-
"""0CE §4 — kor kume sinamasi, DONMUS duzeltmeyle (out/lmduz_dhat_DONMUS.json, sha 456ac370...).
Kullanim: python3 lmduz_kor.py A0 A1   (101 150 = IKINCIL, saf degil; 151+ = ASIL)"""
import sys, os, json
import numpy as np
sys.path.insert(0, '/home/claude/an'); sys.path.insert(0, '/home/claude/orbita_hat')
import lmduz_veri as V, lmduz_cv as C, params

D = json.load(open('/home/claude/an/out/lmduz_dhat_DONMUS.json'))
EL = '/home/claude/ormorjen-tr/kohort/kor_test/elle'
A0, A1 = int(sys.argv[1]), int(sys.argv[2])
K = []
for i in range(A0, A1 + 1):
    d = 'denek%d' % i
    kf = EL + '/%s_KONTROL.json' % d
    if not os.path.exists(kf) or not json.load(open(kf)).get('bt_dicom_ozdes'):
        continue
    o = V.oto(d)
    lm, eg = params.load_scene(EL + '/landmark/' + d)
    e = ({V._ad(a): np.asarray(v, float).reshape(-1, 3)[0] for a, v in lm.items()}, {})
    if o is None or any(b + '-' + s not in e[0] or b + '-' + s not in o[0] for b in V.NOK for s in 'rl') or len(o[1]) < 2:
        print('atlandi', d); continue
    K.append((d, o, e))
rng = np.random.default_rng(20261206)
print('kor kume %d-%d: n=%d' % (A0, A1, len(K)))
out = {}
for b in V.NOK:
    dh = np.array(D['dhat'][b])
    t = np.array([C.hata(o, e, b) for _, o, e in K]); y = np.array([C.hata(o, e, b, dh) for _, o, e in K])
    r = C.sinama(t, y, rng); r['aday'] = b in D['aday']
    r['anlamli_kotulesme'] = bool(r['p'] < 0.05 and not r['yon'])
    out[b] = r
    print('%-5s %s taban %.3f yeni %.3f iyilesme %+.3f GA %s p %.2g loo %d/%d%s'
          % (b, 'ADAY ' if r['aday'] else '     ', r['taban_ort'], r['yeni_ort'], r['iyilesme_ort'], r['GA'], r['p'],
             r['loo_korunan'], r['n'], '  ** ANLAMLI KOTULESME' if r['anlamli_kotulesme'] else ''))
json.dump(dict(kume=[A0, A1], denekler=[d for d, _, _ in K], sonuc=out),
          open('/home/claude/an/out/lmduz_kor_%d_%d.json' % (A0, A1), 'w'), indent=1)
