# -*- coding: utf-8 -*-
"""0BY on kayit sinavi: Po (0BW F) ve Or cercevesi kollarini kosar, kural Y ile secer, ELLE'ye karsi degerlendirir.
Kullanim: python3 sinav_0BY.py kos denek34 ...   (eksik kollari kosar; GECICI_SIL=1 ise gecici siler)
          python3 sinav_0BY.py degerlendir"""
import sys, os, json, glob
import numpy as np
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
AN = '/home/claude/an'; REPO = '/home/claude/ormorjen-tr/kohort'; MRK = '/home/claude/veri_disk/otomatik_landmark'
CIK = AN + '/out/0BY'
KUME = 'denek34 denek58 denek70 denek78 denek218 denek241 denek254 denek262'.split()
OR_YANLIS = 'denek34 denek218 denek241 denek254'.split()


def ali_yol(d):
    return AN + ('/out/ali2/denek262_hizala.json' if d == 'denek262' else '/out/ali/%s.json' % d)


def kol_yol(d, kol):
    return '%s/%s/%s.json' % (CIK, kol, d)


def mrk_kimlik(d, kol):
    return '%s_0BY_%s' % (d, kol.upper())


def kos(d, kol):
    f = kol_yol(d, kol)
    if os.path.exists(f):
        return
    os.makedirs(os.path.dirname(f), exist_ok=True)
    if kol == 'po':   # ayni kod surumuyle zaten kosulmus Po kolu varsa yeniden kosma (kohortF / 0BW / kesif)
        for g in (AN + '/out/kohortF/%s.json' % d, AN + '/out/0BW/F/%s.json' % d, AN + '/out/kesif_ali2/%s.json' % d):
            if os.path.exists(g):
                J = json.load(open(g))
                if J.get('durum', 'BITTI') == 'BITTI' and J.get('mrk') and os.path.isdir(J['mrk']):
                    J.update(kol='po', kaynak=g); json.dump(J, open(f, 'w'), ensure_ascii=False, indent=1); return
    os.environ['ORBITA_ATLAS_EK'] = '_F'; os.environ['ORBITA_HIZALA'] = ali_yol(d); os.environ['ORBITA_EKSEN'] = kol
    import otomasyon2 as O
    from sinav_0BV import ac, SP
    from ali_kos import sil
    try:
        rap = O.calistir(ac(d), mrk_kimlik(d, kol))
        R = dict(denek=d, kol=kol, durum='BITTI', hizalama=rap.get('hizalama'), olcum=rap['olcum'], mrk=rap.get('mrk_klasoru'),
                 red=[u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED'])
    except SystemExit as e:          # hat 'DURDU' ile cikar (or. orbita bulunamadi)
        R = dict(denek=d, kol=kol, durum='DURDU ' + str(e))
    except Exception as e:
        R = dict(denek=d, kol=kol, durum='HATA ' + repr(e))
    json.dump(R, open(f, 'w'), ensure_ascii=False, indent=1, default=float)
    print('SONUC', d, kol, R['durum'], (R.get('olcum') or {}).get('hacim_sag'), (R.get('olcum') or {}).get('hacim_sol'), flush=True)
    if os.environ.get('GECICI_SIL') == '1':
        for x in ('%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d)):
            sil(x)


def rim_roll(mrk_dir):
    c = []
    for S in ('sag', 'sol'):
        m = json.load(open('%s/OTO_rim_%s.mrk.json' % (mrk_dir, S)))['markups'][0]
        c.append((np.array([q['position'] for q in m['controlPoints']]) * [-1, -1, 1]).mean(0))
    v = c[0] - c[1]
    return float(np.degrees(np.arctan2(v[2], v[0])))


def theta_or(d):
    import atlas_F_kur as F
    a = json.load(open(ali_yol(d)))['ras']
    v = F.frankfort_R(a) @ (np.array(a['ROr']) - a['LOr'])
    return float(np.degrees(np.arctan2(v[2], v[0])))


def noktalar_ozgun(J):
    """F kolu landmarklarini ozgun RAS'a cevirir."""
    R = np.array(J['hizalama']['R']); c = np.array(J['hizalama']['merkez']); out = {}
    for f in glob.glob(J['mrk'] + '/OTO_*.mrk.json'):
        k = os.path.basename(f)[4:-9]
        if k.startswith('rim'):
            continue
        p = np.array(json.load(open(f))['markups'][0]['controlPoints'][0]['position']) * [-1, -1, 1]
        out[k] = (p - c) @ R + c
    return out


class _Analiz:
    """analiz_0BW'deki tanimlarin birebir kopyasi (o modul ice aktarilinca kendi sonucunu yeniden yaziyor)."""
    OLC = {'OW_ort': ('OW_sag', 'OW_sol'), 'OH_ort': ('OH_sag', 'OH_sol'), 'IOD_d': ('IOD_d',), 'IOD_mf': ('IOD_mf',),
           'BOW_ek': ('BOW_ek',), 'BOW_fmo': ('BOW_fmo',), 'hacim_ort': ('hacim_sag', 'hacim_sol')}

    @staticmethod
    def sayi(x):
        try:
            v = float(x); return v if np.isfinite(v) else None
        except (TypeError, ValueError):
            return None

    def hatalar(self, O, G):
        if O is None:
            return None
        s = self.sayi; h = {}
        for m, ks in self.OLC.items():
            v = [abs(s(O.get(k)) - G[k]) for k in ks if s(O.get(k)) is not None and G.get(k) is not None]
            h[m] = float(np.mean(v)) if len(v) == len(ks) else None
        h['_OW'] = max(abs(s(O.get(k)) - G[k]) for k in ('OW_sag', 'OW_sol')) if all(s(O.get(k)) is not None for k in ('OW_sag', 'OW_sol')) else None
        h['_hac'] = max(abs(s(O.get(k)) - G[k]) for k in ('hacim_sag', 'hacim_sol')) if all(s(O.get(k)) is not None for k in ('hacim_sag', 'hacim_sol')) else None
        return h

    @staticmethod
    def felaket(h):
        return h is None or h['_OW'] is None or h['_hac'] is None or h['_OW'] > 5 or h['_hac'] > 3


def degerlendir():
    A = _Analiz()
    S = {}
    for d in KUME:
        Jp, Jo = json.load(open(kol_yol(d, 'po'))), json.load(open(kol_yol(d, 'or')))
        rp = rim_roll(Jp['mrk']) if Jp.get('durum', 'BITTI') == 'BITTI' else float('inf')
        ro = rim_roll(Jo['mrk']) if Jo.get('durum') == 'BITTI' else float('inf')   # olcemeyen kol secilemez
        th = theta_or(d)
        if abs(th) <= 5:
            sec = 'po'
        else:
            sec = 'or' if abs(ro) < abs(rp) - 1.0 else 'po'
        rs = ro if sec == 'or' else rp
        S[d] = dict(theta_or=round(th, 1), rho_po=round(rp, 1), rho_or=round(ro, 1), secim=sec, uyari=abs(rs) > 5,
                    Fo=Jp.get('olcum'), Yo=(Jo if sec == 'or' else Jp).get('olcum'))
        e = '%s/elle_duzeltme/%s_ELLE_OLCUM.json' % (REPO, d)
        if os.path.exists(e):
            G = json.load(open(e))['olcum']
            S[d].update(hF=A.hatalar(S[d]['Fo'], G), hY=A.hatalar(S[d]['Yo'], G))
            S[d].update(felF=A.felaket(S[d]['hF']), felY=A.felaket(S[d]['hY']))
    ort = [d for d in KUME if 'hF' in S[d]]
    oran = {}
    for m in A.OLC:
        a = [S[d]['hF'][m] for d in ort if S[d]['hF'][m] is not None and S[d]['hY'][m] is not None]
        y = [S[d]['hY'][m] for d in ort if S[d]['hF'][m] is not None and S[d]['hY'][m] is not None]
        oran[m] = dict(MAE_F=round(float(np.mean(a)), 3), MAE_Y=round(float(np.mean(y)), 3), oran=round(float(np.mean(y) / np.mean(a)), 3), n=len(a))
    gm = float(np.exp(np.mean([np.log(v['oran']) for v in oran.values() if v['oran'] > 0])))
    fF = sum(S[d]['felF'] for d in ort); fY = sum(S[d]['felY'] for d in ort)
    o3 = sum(S[d]['secim'] == 'po' for d in OR_YANLIS)
    # O4: denek262 noktalari
    from glob import glob as _g
    K = '/tmp/claude-0/-home-claude/9f46a888-8a38-562b-887d-ad413187b1aa/scratchpad/k262_kontrol/x'
    E = {os.path.basename(f)[4:-9]: np.array(json.load(open(f))['markups'][0]['controlPoints'][0]['position']) * [-1, -1, 1]
         for f in _g(K + '/OTO_*.mrk.json') if 'rim' not in f}
    n262 = {}
    for kol in ('po', 'or'):
        P = noktalar_ozgun(json.load(open(kol_yol('denek262', kol))))
        n262[kol] = round(float(np.mean([np.linalg.norm(P[k] - E[k]) for k in E])), 2)
    n262Y = n262[S['denek262']['secim']]
    R = dict(olgu={d: {k: v for k, v in S[d].items() if k not in ('Fo', 'Yo')} for d in KUME}, oran=oran, geo_ort=round(gm, 3),
             Ö1=gm < 1.0, felaket_F=fF, felaket_Y=fY, Ö2=fY <= fF, or_yanlis_po_secilen=o3, Ö3=o3 >= 3,
             nokta262=n262, Ö4=n262Y < n262['po'])
    R['karar'] = 'Y BENIMSENIR' if all(R[k] for k in ('Ö1', 'Ö2', 'Ö3', 'Ö4')) else 'Y GIRMEZ'
    json.dump(R, open(CIK + '/sonuc.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print(json.dumps({k: v for k, v in R.items() if k != 'olgu'}, ensure_ascii=False, indent=1, default=float))
    for d in KUME:
        print(d, {k: v for k, v in R['olgu'][d].items() if k in ('theta_or', 'rho_po', 'rho_or', 'secim', 'uyari', 'felF', 'felY')})


if __name__ == '__main__':
    if sys.argv[1] == 'kos':
        for d in sys.argv[2:]:
            for kol in ('po', 'or'):
                kos(d, kol)
    else:
        degerlendir()
