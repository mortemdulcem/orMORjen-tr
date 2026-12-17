# -*- coding: utf-8 -*-
"""KOR TEST duzeltme paketi isleme (on kayit: kohort/kor_test/elle/ON_KAYIT_kor_duzeltme_101_120.md).
egitim/ ve kat atamasi YOK. Kullanim: python3 kor_duz_isle.py <n>"""
import sys, os, glob, json, shutil, subprocess, hashlib, time
import numpy as np, SimpleITK as S
n = sys.argv[1]; d = 'denek' + n
SP = '/tmp/claude-0/-home-claude/9f46a888-8a38-562b-887d-ad413187b1aa/scratchpad/kd_' + n
A = '/mnt/user-data/attachments/9f46a888-8a38-562b-887d-ad413187b1aa'
R = '/home/claude/ormorjen-tr/kohort/kor_test'
LOG = R + '/../silme_kaydi/2026-11-30_kor_teslim_klasorleri.txt'
# 2026-12-17: adi yanlis yazilmis paket (or. 'dneke375_...') KOR_PAKET ile acikca verilir
pk = os.environ.get('KOR_PAKET') or sorted(glob.glob('/mnt/user-data/uploads/%s_slicer_*.rar' % d) + glob.glob(A + '/*-%s_slicer_*.rar' % d))[0]
shutil.rmtree(SP, ignore_errors=True); os.makedirs(SP + '/x'); os.makedirs(SP + '/d')
env = dict(os.environ, LANG='C.UTF-8', LC_ALL='C.UTF-8')
subprocess.run(['unrar', 'x', '-idq', '-o+', pk, SP + '/x/'], env=env)
kl = os.path.dirname(glob.glob(SP + '/x/**/*.mrml', recursive=True)[0])
ct = max([f for f in glob.glob(kl + '/*.nrrd') if not f.endswith('.seg.nrrd')], key=os.path.getsize)
# 1) BT = ham DICOM mi
P = S.GetArrayFromImage(S.ReadImage(ct))
_parca = sorted(glob.glob(A + '/*-%sd_com.rar' % d) + glob.glob(A + '/*-%sd_com.part*.rar' % d))
# 2026-12-17: 301-400 DICOM'lari uploads'ta 'denekNd\u0131com.rar'; yeni DICOM verilen denekte sinav_0BV.SABIT esastir
sys.path.insert(0, '/home/claude/an'); from sinav_0BV import SABIT
if d in SABIT:
    _parca = [f if f.startswith('/') else A + '/' + f for f in SABIT[d]]
elif not _parca:
    _parca = sorted(glob.glob('/mnt/user-data/uploads/%sd\u0131com.rar' % d))
if _parca and not os.environ.get('KOR_DICOM_YOK'):
    for i, f in enumerate(_parca):
        shutil.copy(f, SP + '/%sd_com.part%d.rar' % (d, i + 1) if len(_parca) > 1 else SP + '/%sd_com.rar' % d)
    _ilk = sorted(glob.glob(SP + '/%sd_com*.rar' % d))[0]
    subprocess.run(['unrar', 'x', '-idq', '-o+', _ilk, SP + '/d/'], env=env)
    sd = [r for r, _, fs in os.walk(SP + '/d') if S.ImageSeriesReader.GetGDCMSeriesIDs(r)]
    rd = S.ImageSeriesReader(); rd.SetFileNames(rd.GetGDCMSeriesFileNames(sd[0])); Dc = S.GetArrayFromImage(rd.Execute())
    bt_ayni = bool(Dc.shape == P.shape and np.array_equal(Dc.astype(np.int64), P.astype(np.int64)))
    sonuc = {'denek': d, 'bt_dicom_ozdes': bt_ayni, 'bt_sekil': [list(Dc.shape), list(P.shape)]}
else:
    # ham DICOM bu oturumda yok: BT kimligi dogrulanamadi; voksel SHA kaydedilir, olcum yapilir, karsilastirmada isaretlenir
    bt_ayni = True
    sonuc = {'denek': d, 'bt_dicom_ozdes': None, 'bt_kontrol': 'DICOM_YOK',
             'bt_voksel_sha256': hashlib.sha256(np.ascontiguousarray(P.astype(np.int64)).tobytes()).hexdigest(), 'bt_sekil': list(P.shape)}
if bt_ayni:
    r = subprocess.run(['python3', '/home/claude/an/elle_olc.py', d, ct, kl], capture_output=True, text=True)
    J = '/home/claude/an/out/elle/%s_ELLE_OLCUM.json' % d
    sonuc['elle_olc'] = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or [''])[-1]
    if os.path.exists(J) and 'BITTI' in sonuc['elle_olc']:
        e = json.load(open(J)); e.pop('slicer_klasoru', None); e['bt'] = {k: e['bt'].get(k) for k in ('kesit', 'voksel_mm', 'kesit_kalinligi')}
        json.dump(e, open(R + '/elle/%s_ELLE_OLCUM.json' % d, 'w'), ensure_ascii=False, indent=1)
    # landmark yedegi (yalniz mrk.json; mrml DICOM alanlari tasir -> depoya girmez)
    os.makedirs(R + '/elle/landmark/' + d, exist_ok=True)
    for f in glob.glob(kl + '/*.mrk.json'):
        shutil.copy(f, R + '/elle/landmark/' + d)
    yerel = '/home/claude/kor_elle/' + d; os.makedirs(yerel, exist_ok=True)
    for f in glob.glob(kl + '/*.seg.nrrd') + glob.glob(kl + '/*.mrml'):
        shutil.copy(f, yerel)
json.dump(sonuc, open(R + '/elle/%s_KONTROL.json' % d, 'w'), ensure_ascii=False, indent=1)
# gecici cikarma (kendi kopyam) kayitla silinir
h = hashlib.sha256(); nb = 0
for f in sorted(glob.glob(SP + '/**', recursive=True)):
    if os.path.isfile(f) and not os.path.islink(f):
        nb += os.path.getsize(f); h.update(f.encode())
shutil.rmtree(SP)
open(LOG, 'a').write('%s UTC gecici cikarma %s %d bayt (paket+DICOM acilimi, kendi kopyam) yol-sha %s\n' % (time.strftime('%F %T', time.gmtime()), SP, nb, h.hexdigest()[:16]))
print('SONUC', d, {True:'BT_OZDES',False:'BT_FARKLI',None:'DICOM_YOK'}[sonuc['bt_dicom_ozdes']], sonuc.get('elle_olc', ''))
