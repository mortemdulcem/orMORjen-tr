# -*- coding: utf-8 -*-
"""0CG §9: 393 denegin 12 landmarki (d, mf, fmo, ek, mso, o; sag/sol), arastirmacinin olcumunu URETEN paketten.
Her aday klasor, olcum json'undaki OW/OH/IOD_mf/IOD_d/BOW_ek/BOW_fmo degerlerini 0,02 mm icinde yeniden uretirse kabul edilir."""
import json, glob, csv, os, numpy as np
K = '/home/claude/ormorjen-tr/kohort'
NOK = ['d', 'mf', 'fmo', 'ek', 'mso', 'o']
def oku(f):
    try:
        return np.array(json.load(open(f))['markups'][0]['controlPoints'][0]['position'], float)
    except Exception:
        return None
def yukle(kl):
    P = {}
    for b in NOK:
        for t in 'rl':
            fs = glob.glob(f'{kl}/*{b}-{t}.mrk.json')
            fs = [f for f in fs if os.path.basename(f).replace('OTO_', '').startswith(f'{b}-{t}')]
            if len(fs) != 1: return None
            P[f'{b}-{t}'] = oku(fs[0])
            if P[f'{b}-{t}'] is None: return None
    return P
def adaylar(d):
    L = sorted(glob.glob(f'{K}/elle_landmark_paket/{d}_*/**/', recursive=True), key=lambda x: ('d\u00fczelt' not in x, x))
    L += [f'{K}/kor_test/elle/landmark/{d}/', f'/home/claude/egitim/{d}/', f'/home/claude/lm_ek/{d}/']
    return [x for x in L if os.path.isdir(x)]
R = [r for r in csv.DictReader(open(K + '/tez/kohort400.csv', encoding='utf-8')) if r['analize_girer'] == '1']
out, yok = {}, []
for r in R:
    d = r['denek']; ok = None
    for kl in adaylar(d):
        P = yukle(kl)
        if P is None: continue
        L = lambda a, b: float(np.linalg.norm(P[a] - P[b]))
        kont = [(L('mf-r', 'ek-r'), r['OW_sag']), (L('mf-l', 'ek-l'), r['OW_sol']), (L('mso-r', 'o-r'), r['OH_sag']),
                (L('mso-l', 'o-l'), r['OH_sol']), (L('mf-r', 'mf-l'), r['IOD_mf']), (L('ek-r', 'ek-l'), r['BOW_ek']),
                (L('d-r', 'd-l'), r['IOD_d']), (L('fmo-r', 'fmo-l'), r['BOW_fmo'])]
        if all(abs(a - float(b)) <= 0.02 for a, b in kont):
            ok = (kl, P); break
    if ok: out[d] = {'kaynak': ok[0].replace(K + '/', ''), 'P': {k: v.round(4).tolist() for k, v in ok[1].items()}}
    else: yok.append(d)
json.dump(out, open(K + '/tez/landmark12_393.json', 'w'), ensure_ascii=False)
print('dogrulanan', len(out), '/', len(R), '; bulunamayan/tutmayan:', yok)
