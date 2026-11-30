#!/bin/bash
# Kor test partisi: ALI -> F+Y -> kapi gecmeyene A -> paket. Kullanim: bash kor_parti.sh 111 120
cd /home/claude/an; L=$(for i in $(seq $1 $2); do echo -n "denek$i "; done); T=out/kor$1_$2
GECICI_SIL=1 python3 -u ali_kos.py $L > ${T}_ali.log 2>&1
GECICI_SIL=1 python3 -u kohort_Y.py $L > ${T}_Y.log 2>&1
for d in $L; do
  if python3 -c "import json,sys; Y=json.load(open('out/kohortY/$d.json')); sys.exit(0 if Y['secim']=='A' and Y.get('durum')!='BITTI' else 1)"; then
    python3 -u kor_A.py $d >> ${T}_A.log 2>&1
    python3 -c "
from ali_kos import sil; from sinav_0BV import SP
for x in ('x_','r_'): sil(SP+'/'+x+'$d')"
  fi
  bash tam_olcum_paket.sh $d > out/paket_$d.log 2>&1; echo PAKET $d $?
done
grep -h "^SONUC\|^SECIM" ${T}_Y.log ${T}_A.log 2>/dev/null; df -h /home/claude | tail -1
