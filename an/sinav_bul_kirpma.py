# -*- coding: utf-8 -*-
"""Sinav (2026-12-06): bul.orbita_bul bellek degisikligi (bincount + sinir kutusu EDT)
eski surumle AYNI ciktiyi veriyor mu? Olcut (kosudan once): her BT'de donen her dizi
np.array_equal / sozlukler birebir esit. Tek fark = degisiklik geri alinir."""
import sys, glob, importlib.util, numpy as np
sys.path.insert(0, '/home/claude/an')
import onisle, bul as YENI
sp_ = importlib.util.spec_from_file_location('bul_eski', sys.argv[1])
ESKI = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(ESKI)


def esit(a, b):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(esit(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(esit(x, y) for x, y in zip(a, b))
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        return np.array_equal(np.asarray(a), np.asarray(b))
    return a == b or (a != a and b != b)


n = ok = 0
for f in sys.argv[2:]:
    h, b = onisle.nrrd_hacim(f)
    ct = np.transpose(h, (2, 1, 0)); org = np.array(b['origin'], float)
    rows = np.diag([b['PixelSpacing'][0], b['PixelSpacing'][1], b['kesit_araligi']])
    r1 = ESKI.orbita_bul(ct, rows, org); k1 = ESKI._KAFA_MERKEZI
    r2 = YENI.orbita_bul(ct, rows, org); k2 = YENI._KAFA_MERKEZI
    e = esit(r1, r2) and np.array_equal(k1, k2)
    n += 1; ok += e
    print(f.split('/')[-2], ct.shape, 'ESIT' if e else 'FARKLI', flush=True)
print('SONUC', ok, '/', n)
