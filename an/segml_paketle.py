# -*- coding: utf-8 -*-
"""0CF — manifest'ten dataset.json + splits_final.json yazar ve Colab'a gidecek tar'i olusturur."""
import json, os, tarfile, hashlib
OUT = '/home/claude/segml/Dataset501_Orbita'
M = json.load(open(OUT + '/manifest.json'))
T = {d: m for d, m in M.items() if m.get('durum') == 'TAMAM'}
json.dump({"channel_names": {"0": "CT"}, "labels": {"background": 0, "orbita": 1},
           "numTraining": len(T), "file_ending": ".nii.gz",
           "overwrite_image_reader_writer": "SimpleITKIO"}, open(OUT + '/dataset.json', 'w'), indent=1)
splits = []
for k in range(5):
    splits.append({"train": sorted(m['kod'] for m in T.values() if m['kat'] != k),
                   "val": sorted(m['kod'] for m in T.values() if m['kat'] == k)})
json.dump(splits, open(OUT + '/splits_final.json', 'w'), indent=1)
tar = '/home/claude/segml/Dataset501_Orbita.tar'  # sonra 3 parcaya bolunur
with tarfile.open(tar, 'w') as t:
    for sub in ('imagesTr', 'labelsTr'):
        for f in sorted(os.listdir(OUT + '/' + sub)):
            if f.split('_0000')[0].split('.')[0] in {m['kod'] for m in T.values()}:
                t.add(OUT + '/' + sub + '/' + f, 'Dataset501_Orbita/%s/%s' % (sub, f))
    t.add(OUT + '/dataset.json', 'Dataset501_Orbita/dataset.json')
    t.add(OUT + '/splits_final.json', 'Dataset501_Orbita/splits_final.json')
h = hashlib.sha256(open(tar, 'rb').read()).hexdigest()
print(len(T), 'olgu; katlar', [len(s['val']) for s in splits], 'tar', os.path.getsize(tar) // 2**20, 'MB sha', h[:16])
