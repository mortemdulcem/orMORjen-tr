# -*- coding: utf-8 -*-
"""Kohort F + 0BY kurali Y (2026-11-29 benimsendi). Kullanim: python3 kohort_Y.py denek1 denek2 ...
Her olgu: Po kolu out/kohortF/<d>.json (yoksa kosulur; KAPI_A ise A) -> |theta_or|>5 ise Or kolu out/kohortF_or/<d>.json
-> oto rim yuvarlanmasi kucuk olan kol secilir (fark<1 derece ya da Or olcemediyse Po) -> out/kohortY/<d>.json.
A, F ve Or ciktilari silinmez; secim ayri dosyada."""
import sys, os, json
import numpy as np
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
os.environ['ORBITA_ATLAS_EK'] = '_F'
import otomasyon2 as O
import atlas_F_kur as F
from sinav_0BV import ac, SP
from ali_kos import sil, disk_mb
from sinav_0BY import rim_roll

AN = '/home/claude/an'
D_PO, D_OR, D_Y = AN + '/out/kohortF', AN + '/out/kohortF_or', AN + '/out/kohortY'
for x in (D_PO, D_OR, D_Y):
    os.makedirs(x, exist_ok=True)


def kos(d, eksen, f, kimlik):
    os.environ['ORBITA_HIZALA'] = '%s/out/ali/%s.json' % (AN, d); os.environ['ORBITA_EKSEN'] = eksen
    R = dict(denek=d, kol=eksen)
    try:
        rap = O.calistir(ac(d), kimlik)
        R.update(durum='BITTI', hizalama=rap.get('hizalama'), olcum=rap['olcum'], mrk=rap.get('mrk_klasoru'),
                 red=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED'],
                 landmark=rap['landmark'].get('nokta'))
    except SystemExit as e:
        R['durum'] = 'DURDU ' + str(e)
    except Exception as e:
        R['durum'] = 'HATA ' + repr(e)
    json.dump(R, open(f, 'w'), ensure_ascii=False, indent=1, default=float)
    print('SONUC', d, eksen, R['durum'], (R.get('olcum') or {}).get('hacim_sag'), (R.get('olcum') or {}).get('hacim_sol'), flush=True)
    return R


for d in sys.argv[1:]:
    fy = '%s/%s.json' % (D_Y, d)
    if os.path.exists(fy):
        continue
    if disk_mb() < 1200:
        print('DUR: disk az'); break
    fa = '%s/out/ali/%s.json' % (AN, d)
    if not os.path.exists(fa):
        print('SONUC', d, 'ALI_YOK', flush=True); continue
    ali = json.load(open(fa))
    Y = dict(denek=d)
    if not ali.get('kapi_gecti'):
        Y.update(secim='A', durum='KAPI_A')
    else:
        fp = '%s/%s.json' % (D_PO, d)
        Jp = json.load(open(fp)) if os.path.exists(fp) else None
        if Jp is None or Jp.get('durum') == 'KAPI_A':   # 2026-11-30: eski bantla yazilmis KAPI_A dosyasi olcum degildir
            Jp = kos(d, 'po', fp, '%s_0BW_F' % d)
        v = F.frankfort_R(ali['ras']) @ (np.array(ali['ras']['ROr']) - ali['ras']['LOr'])
        th = float(np.degrees(np.arctan2(v[2], v[0])))
        rp = rim_roll(Jp['mrk']) if Jp.get('durum') == 'BITTI' else float('inf')
        Y.update(theta_or=round(th, 2), rho_po=round(rp, 2))
        sec = 'po'
        if abs(th) > 5:
            fo = '%s/%s.json' % (D_OR, d)
            Jo = json.load(open(fo)) if os.path.exists(fo) else kos(d, 'or', fo, '%s_0BY_OR' % d)
            ro = rim_roll(Jo['mrk']) if Jo.get('durum') == 'BITTI' else float('inf')
            Y['rho_or'] = round(ro, 2) if np.isfinite(ro) else None
            if abs(ro) < abs(rp) - 1.0:
                sec = 'or'
        J = Jp if sec == 'po' else Jo
        rs = Y['rho_po'] if sec == 'po' else Y['rho_or']
        Y.update(secim=sec, durum=J.get('durum'), olcum=J.get('olcum'), red=J.get('red'), mrk=J.get('mrk'),
                 hizalama=J.get('hizalama'), uyari_cerceve_yuvarlanma=bool(rs is None or not np.isfinite(rs) or abs(rs) > 5))
    json.dump(Y, open(fy, 'w'), ensure_ascii=False, indent=1, default=float)
    print('SECIM', d, Y['secim'], Y.get('theta_or'), Y.get('rho_po'), Y.get('rho_or'), Y.get('uyari_cerceve_yuvarlanma'), flush=True)
    if os.environ.get('GECICI_SIL') == '1':
        for x in ('%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d)):
            sil(x)
