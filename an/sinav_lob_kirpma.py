# -*- coding: utf-8 -*-
"""Sinav (2026-12-06): lob_temizle sinir-kutusu kirpmasi tam hacimle BIREBIR ayni mi?
Olcut (kosudan once): her vakada np.array_equal == True; tek fark = basarisiz, degisiklik geri alinir.
Girdi: gercek orbita segmentasyonlari; her birine dar boyunlu yapay lob ve kopuk parca eklenir,
tam boyutlu bir hacme gomulur (kenara degen durum dahil)."""
import sys, glob, numpy as np, nrrd
sys.path.insert(0, '/home/claude/an')
import rayseg as R

segs = sorted(glob.glob('/home/claude/gelen2/*/*/*_Segmentation.seg.nrrd'))[:12]
rng = np.random.default_rng(0)
n = bas = 0
for f in segs:
    a, h = nrrd.read(f)
    if a.ndim == 4:
        a = a.any(0)
    a = a > 0
    sp = np.diag(h['space directions'][-3:]).astype(float) if 'space directions' in h else np.array([.5, .5, 1.])
    rows = np.diag(np.abs(sp))
    for v in range(3):
        V = np.zeros((300, 300, 160), bool)
        nz = np.array(np.nonzero(a)); nz -= nz.min(1, keepdims=True)
        if v == 2:
            off = np.array([0, 0, 0])                      # kenara degen
        else:
            off = rng.integers(5, 40, 3)
        idx = nz + off[:, None]
        ok = (idx < np.array(V.shape)[:, None]).all(0)
        V[tuple(idx[:, ok])] = True
        c = idx[:, ok].max(1)
        # dar boyunlu lob + kopuk parca
        x, y, z = [min(int(q), s - 12) for q, s in zip(c, V.shape)]
        V[x:x + 8, y - 1:y + 1, z - 1:z + 1] = True
        V[x + 4:x + 12, y - 4:y + 4, z - 4:z + 4] = True
        V[5:9, 280:290, 150:155] = True
        es = np.array_equal(R._lob_temizle_tam(V, rows), R.lob_temizle(V, rows))
        n += 1; bas += es
        print(f.split('/')[-1], v, 'ESIT' if es else 'FARKLI', flush=True)
print('SONUC', bas, '/', n)
