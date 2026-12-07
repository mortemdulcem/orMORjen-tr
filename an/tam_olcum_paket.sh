#!/bin/bash
# Tam otomatik olcum paketi (kohort F+Y sonucundan): ozgun cerceveye geri cevrilmis noktalar + ozgun cercevede
# segmentasyon + Slicer sahnesi (.mrb) + OKU.txt. Kullanim: bash tam_olcum_paket.sh denek287
set -e
d=$1; AN=/home/claude/an; SPAD=/tmp/claude-0/-home-claude/9f46a888-8a38-562b-887d-ad413187b1aa/scratchpad
cd $AN
python3 - "$d" <<'E'
import json,glob,os,sys,numpy as np
d=sys.argv[1]; Y=json.load(open('/home/claude/an/out/kohortY/%s.json'%d)); assert Y['secim'] in ('po','or') or (Y['secim']=='A' and Y.get('durum')=='BITTI'), 'olcum yok'
A=Y['secim']=='A'   # A: hizalamasiz hat, noktalar zaten ozgun cercevede
if not A: R=np.array(Y['hizalama']['R']); c=np.array(Y['hizalama']['merkez'])
D='/home/claude/veri_disk/otomatik_landmark/%s_Y_OZGUN_CERCEVE'%d; os.makedirs(D,exist_ok=True)
for f in sorted(glob.glob(Y['mrk']+'/*.mrk.json')):
    M=json.load(open(f)); m=M['markups'][0]; assert m.get('coordinateSystem','LPS')=='LPS'
    for cp in ([] if A else m['controlPoints']):
        ras=np.array(cp['position'])*[-1,-1,1]; cp['position']=list(((ras-c)@R+c)*[-1,-1,1])
    json.dump(M,open(D+'/'+os.path.basename(f),'w'),indent=1)
E
python3 oto_seg_paket.py $d /home/claude/veri_disk/otomatik_landmark/${d}_Y_OZGUN_CERCEVE | tail -1
SILME_ONAY='arastirmaci 2026-11-28 18:41 "1" (bu isin gecici dosyalari)' python3 -c "
from ali_kos import sil
from sinav_0BV import SP
for x in ('x_','r_'): sil(SP+'/'+x+'$d')"
P=/home/claude/${d}_sahne; mkdir -p $P; cp /home/claude/${d}_oto_teslim/* $P/
cp /home/claude/an/sablon/CT-AAA.vp.json $P/   # 2026-12-07: denek262 paketi silindi; ayni dosya depodan (elle_landmark_paket)
python3 - "$d" <<'E'
import re,json,sys,xml.dom.minidom as mx
d=sys.argv[1]; P='/home/claude/%s_sahne'%d
s=open('/home/claude/egitim/denek262/2026-11-29-Scene.mrml').read()
s=s.replace('fileName="4%201.25MM%20BONE.nrrd"','fileName="%s_BT.nrrd"'%d).replace('denek262_Segmentation','%s_Segmentation'%d)
s=s.replace('references="storage:vtkMRMLTableStorageNode1;"','references=""'); s=re.sub(r'<TableStorage\s[^>]*>\s*</TableStorage>','',s)
s=s.replace('4 1.25MM BONE','%s_BT'%d).replace('denek262',d); assert 'Table.tsv' not in s
open('%s/%s_Sahne.mrml'%(P,d),'w').write(s); mx.parse('%s/%s_Sahne.mrml'%(P,d))
Y=json.load(open('/home/claude/an/out/kohortY/%s.json'%d)); o=Y['olcum']; h=json.load(open('/home/claude/an/out/kohortY/%s_ozgun_seg.json'%d))
if Y['secim']=='A':
    bas='%s — TAM OTOMATIK OLCUM (yontem A, HIZALAMASIZ: ALI kulak/orbita noktalari kabul sinirinin disinda). DIKKAT: noktalari ozellikle kontrol et.'%d
else:
    rho=Y['rho_or'] if Y['secim']=='or' else Y['rho_po']
    bas='%s — TAM OTOMATIK OLCUM (yontem F + kural Y; secilen eksen %s, theta_or %.2f, rim yuvarlanmasi %.2f derece)'%(d,{'po':'kulak deligi','or':'orbita alt kenari'}[Y['secim']],Y['theta_or'],rho)
L=[bas,
   'Denetim RED: %s. Arastirmaci olcumu DEGILDIR.'%(', '.join(Y.get('red') or []) or 'yok'),'',
   'Segmentasyon hacmi (ozgun BT cercevesinde maske voksel sayimi): sag %.3f  sol %.3f cm3'%(h['hacim_sag'],h['hacim_sol']),
   'Hat hacmi (hizalanmis cercevede): sag %.3f  sol %.3f cm3'%(o['hacim_sag'],o['hacim_sol']),'','Tum olcumler:']
L+=['  %-22s %s'%(k,round(v,3)) for k,v in o.items() if isinstance(v,(int,float))]
L+=['','Slicer: bu .mrb dosyasini Slicer penceresine surukle-birak.']
open(P+'/OKU.txt','w',encoding='utf-8').write('\n'.join(L)+'\n')
E
O=$SPAD/${d}_tam_olcum.mrb; rm -f $O; (cd /home/claude && zip -qr $O ${d}_sahne); ls -l $O
