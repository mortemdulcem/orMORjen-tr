# -*- coding: utf-8 -*-
"""0BV sinavi: rim yedek kurali. Kullanim: RIM_KADEME=B|Z8|A python3 sinav_0BV.py <mod> <denek> ...
Her olgu icin DICOM'u yukleme RAR'indan gecici acar, tam hatti <denek>_0BV_<mod> kimligiyle kosar,
arastirmaci olcumune (egitim/<denek> + elle_duzeltme ELLE json) karsi nokta ve hacim hatasini yazar.
Cikti: out/0BV/<mod>/<denek>.json"""
import sys, os, json, glob, subprocess, shutil, itertools, traceback
import numpy as np
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
os.environ.setdefault('LANG', 'C.UTF-8')
import params
import otomasyon2 as O
from yontem_sinavi_yard import ad_duzelt

ATT = '/mnt/user-data/attachments/9f46a888-8a38-562b-887d-ad413187b1aa'
SP = '/tmp/claude-0/-home-claude/9f46a888-8a38-562b-887d-ad413187b1aa/scratchpad/0BV'
EG = '/home/claude/egitim'; REPO = '/home/claude/ormorjen-tr/kohort'
PTS = ['d', 'mf', 'mso', 'fmo', 'ek', 'o', 'apex']
SABIT = {'denek10': ['78073eb1-denek10d_com.part1.rar', '110c482c-denek10d_com.part2.rar'],
         'denek78': ['225d1738-denek78d_com.part1.rar', 'd38f0202-denek78d_com.part2.rar'],
         # denek255: ekler kalibinda arsiv yok; iki yukleme (14.11 ve 28.11) SHA-256 ile birebir ayni (edf78122...), 155 kayit
         'denek255': ['/mnt/user-data/uploads/denek255d\u0131com.rar'],
         # denek317: arastirmaci 2026-12-13'te yeni DICOM yukledi (denek317d\u0131com_1.rar, 98 MB; eski 34 MB). Yenisi kullanilir.
         'denek317': ['/mnt/user-data/uploads/denek317d\u0131com_1.rar'],
         # denek331: arastirmaci 2026-12-13 05:31'de yeni DICOM yukledi (denek331d\u0131com_1.rar, 74 MB; eski 37 MB, RED). Yenisi kullanilir.
         'denek331': ['/mnt/user-data/uploads/denek331d\u0131com_1.rar'],
         # denek335: arastirmaci 2026-12-13 13:30'da yeni DICOM yukledi (eski RED). Yenisi kullanilir.
         'denek335': ['/mnt/user-data/attachments/9f46a888-8a38-562b-887d-ad413187b1aa/22abc925-denek335d_com.rar'],
         # denek357: arastirmaci 2026-12-13 13:45'te yeni DICOM yukledi (eski RED). Yenisi kullanilir.
         'denek357': ['/mnt/user-data/attachments/9f46a888-8a38-562b-887d-ad413187b1aa/c3cafcdb-denek357d_com.rar'],
         # denek400: arastirmaci 2026-12-17 22:19'da yeni DICOM yukledi (eski RED). Yenisi kullanilir.
         'denek400': ['/mnt/user-data/uploads/94d36c5d-denek400d_com.rar']}


def ac(denek):
    d = SP + '/x_' + denek
    if os.path.isdir(d):
        se = sorted(glob.glob(d + '/**/se0*', recursive=True))
        if se:
            return se[0]
    os.makedirs(SP + '/r_' + denek, exist_ok=True); os.makedirs(d, exist_ok=True)
    n = denek[5:]
    if denek in SABIT:
        setler = [SABIT[denek]]
    else:
        # 2026-12-06: denek199 dort parcali geldi; parca sayisi sabit degil (part1..partK, K>=2)
        parcalar, k = [], 1
        while True:
            # 2026-12-06: denek188 sifir dolgulu adlandi (part01..part04); iki bicim de kabul
            pk = sorted(set(os.path.basename(f) for f in glob.glob(ATT + '/*-denek%sd_com.part%d.rar' % (n, k))
                            + glob.glob(ATT + '/*-denek%sd_com.part%02d.rar' % (n, k))))
            if not pk:
                break
            parcalar.append(pk); k += 1
        tek = sorted(os.path.basename(f) for f in glob.glob(ATT + '/*-denek%sd_com.rar' % n))
        setler = ([list(x) for x in itertools.product(*parcalar)] if len(parcalar) >= 2 else []) + [[t] for t in tek]
        if not setler:   # 2026-11-29: 23 kohort denegi yalniz uploads'ta (denekNd\u0131com.rar); ekler kaliba uymuyor
            setler = [[f] for f in sorted(glob.glob('/mnt/user-data/uploads/denek%sd\u0131com.rar' % n))]
    for st in setler:
        r = SP + '/r_' + denek
        for f in glob.glob(r + '/*'):
            os.remove(f)
        if len(st) == 1:
            os.symlink(st[0] if st[0].startswith('/') else ATT + '/' + st[0], r + '/a.rar'); ilk = r + '/a.rar'
        else:
            for i, f in enumerate(st):
                os.symlink(f if f.startswith('/') else ATT + '/' + f, r + '/a.part%d.rar' % (i + 1))
            ilk = r + '/a.part1.rar'
        if subprocess.run(['unrar', 't', '-idq', ilk], capture_output=True).returncode != 0:
            continue
        subprocess.run(['unrar', 'x', '-idq', '-o+', ilk, d + '/'], check=True)
        se = sorted(glob.glob(d + '/**/se0*', recursive=True))
        if se:
            return se[0]
    raise RuntimeError('arsiv acilamadi')


def main():
    mod = sys.argv[1]
    os.makedirs('/home/claude/an/out/0BV/' + mod, exist_ok=True)
    for denek in sys.argv[2:]:
        cik = '/home/claude/an/out/0BV/%s/%s.json' % (mod, denek)
        if os.path.exists(cik):
            continue
        R = dict(denek=denek, mod=mod)
        try:
            se = ac(denek)
            rap = O.calistir(se, '%s_0BV_%s' % (denek, mod))
            R['durum'] = 'BITTI'; R['rim_kademe'] = rap.get('rim_kademe')
            R['red'] = [u['kapi'] + ':' + str(u.get('taraf')) for u in rap['denetim'].get('uyari', []) if u.get('sonuc') == 'RED']
            g_lm, _ = ad_duzelt(*params.load_scene(EG + '/' + denek))
            a_lm, _ = ad_duzelt(*params.load_scene(rap['mrk_klasoru']))
            R['nokta'] = {p + '-' + s: round(float(np.linalg.norm(a_lm[p + '-' + s] - g_lm[p + '-' + s])), 3)
                          for p in PTS for s in 'rl' if p + '-' + s in a_lm and p + '-' + s in g_lm}
            G = json.load(open('%s/elle_duzeltme/%s_ELLE_OLCUM.json' % (REPO, denek)))['olcum']
            R['hacim_hata'] = {S: round(float(rap['olcum']['hacim_' + S] - G['hacim_' + S]), 3) for S in ('sag', 'sol')}
            R['hacim_oto'] = {S: rap['olcum']['hacim_' + S] for S in ('sag', 'sol')}
            R['felaket'] = bool(max(R['nokta'].values()) > 10 or max(abs(v) for v in R['hacim_hata'].values()) > 3)
        except SystemExit as e:
            R['durum'] = str(e)
        except Exception as e:
            R['durum'] = 'HATA ' + repr(e); traceback.print_exc()
        json.dump(R, open(cik, 'w'), ensure_ascii=False, indent=1)
        print('SONUC', json.dumps(R, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
