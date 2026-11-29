# Kesif: ALI iki gecis + F + kural Y, tek olgu. Kullanim: python3 kesifY.py denek267
import sys, os, json
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
os.environ['ORBITA_ATLAS_EK'] = '_F'
import numpy as np, otomasyon2 as O, atlas_F_kur as F
from sinav_0BV import ac
from sinav_0BY import rim_roll
d = sys.argv[1]; AN = '/home/claude/an'; H = '%s/out/ali2/%s_hizala.json' % (AN, d)
os.environ['ORBITA_HIZALA'] = H
a = json.load(open(H))['ras']; v = F.frankfort_R(a) @ (np.array(a['ROr']) - a['LOr']); th = float(np.degrees(np.arctan2(v[2], v[0])))
kol = {}
for e in (['po', 'or'] if abs(th) > 5 else ['po']):
    os.environ['ORBITA_EKSEN'] = e
    try:
        rap = O.calistir(ac(d), '%s_KESIF_ALI2_Y_%s' % (d, e.upper()))
        kol[e] = dict(durum='BITTI', olcum=rap['olcum'], mrk=rap['mrk_klasoru'], hizalama=rap['hizalama'],
                      red=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED'],
                      uyari=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') != 'RED'])
        kol[e]['rho'] = rim_roll(kol[e]['mrk'])
    except SystemExit as x:
        kol[e] = dict(durum='DURDU ' + str(x), rho=float('inf'))
sec = 'or' if 'or' in kol and abs(kol['or']['rho']) < abs(kol['po']['rho']) - 1 else 'po'
R = dict(denek=d, kesif=True, yontem='ALI iki gecis + F + Y (iki gecis on kayitsiz)', theta_or=th, secim=sec, kollar=kol)
os.makedirs(AN + '/out/kesif_ali2', exist_ok=True)
json.dump(R, open('%s/out/kesif_ali2/%s_Y.json' % (AN, d), 'w'), ensure_ascii=False, indent=1, default=float)
print('SECIM', sec, 'theta %.1f' % th, {e: round(k['rho'], 1) for e, k in kol.items()})
o = kol[sec]['olcum']; print({k: o.get(k) for k in ('OW_sag', 'OW_sol', 'OH_sag', 'OH_sol', 'IOD_d', 'IOD_mf', 'BOW_ek', 'BOW_fmo', 'hacim_sag', 'hacim_sol')}, kol[sec]['red'], kol[sec]['uyari'], kol[sec]['mrk'])
