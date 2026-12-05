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
  bash tam_olcum_paket.sh $d > out/paket_$d.log 2>&1; R=$?; echo PAKET $d $R
  # 2026-12-05 onay ('Onayliyroum ucunu'): mrb olusup butunlugu dogrulaninca teslim/sahne hemen silinir, kayda yazilir
  M=/tmp/claude-0/-home-claude/9f46a888-8a38-562b-887d-ad413187b1aa/scratchpad/${d}_tam_olcum.mrb
  if [ $R -eq 0 ] && [ -s "$M" ] && unzip -tq "$M" >/dev/null 2>&1; then
    SK=/home/claude/ormorjen-tr/kohort/silme_kaydi/2026-11-30_kor_teslim_klasorleri.txt
    echo "# $(date -u +%F' '%H:%M) UTC - $d teslim/sahne, mrb dogrulandi (onay: 5 Ara 12:47 'Onayliyroum ucunu')" >> $SK
    for p in /home/claude/${d}_oto_teslim /home/claude/${d}_sahne; do [ -d "$p" ] || continue
      echo "$p  $(du -sb $p|cut -f1) bayt  icerik-sha256 $(cd $p && find . -type f -print0|sort -z|xargs -0 sha256sum|sha256sum|cut -c1-16)" >> $SK; rm -rf "$p"; done
  else echo "TESLIM SILINMEDI $d (paket ya da mrb dogrulanamadi)"; fi
done
grep -h "^SONUC\|^SECIM" ${T}_Y.log ${T}_A.log 2>/dev/null; df -h /home/claude | tail -1
