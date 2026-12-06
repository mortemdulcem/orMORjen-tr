#!/bin/bash
# Kor denegi onceliklendir: segml hazirligini durdur, olc, hazirligi surdur. Kullanim: bash kor_tek_oncelikli.sh 195
cd /home/claude/an; export LANG=C.UTF-8 LC_ALL=C.UTF-8
pkill -f segml_hazirla.py; sleep 3
python3 -c "
import json,glob; from ali_kos import sil; from sinav_0BV import SP
M=json.load(open('/home/claude/segml/Dataset501_Orbita/manifest.json'))
for p in glob.glob(SP+'/x_denek*')+glob.glob(SP+'/r_denek*'):
    d=p.split('_',1)[1] if '/x_' in p or '/r_' in p else ''
    d=p.rsplit('/',1)[1][2:]
    if not d.startswith('denek'): continue
    n=int(d[5:])
    if (n<=100 or 201<=n<=300): sil(p)"
bash kor_parti.sh $1 $1
python3 -u segml_hazirla.py >> out/segml_hazirla.log 2>&1
