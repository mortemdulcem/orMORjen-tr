# -*- coding: utf-8 -*-
"""Kapidan gecmeyen denekler icin porion yardimci gorselleri: ALI'nin RPo/LPo noktasindan gecen
aksiyel / koronal / sagital kesitler (60 mm pencere, 0,2 mm/piksel, gercek mm olcegi), nokta arti ile.
Kullanim: python3 porion_gorsel.py denek6 denek9 ...   Cikti: <SP>/porion_isaretleme/gorsel/<d>_porion.png"""
import sys, os, json
sys.path.insert(0, '/home/claude/orbita_hat'); sys.path.insert(0, '/home/claude/an')
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
import onisle
from sinav_0BV import ac, SP
from ali_kos import sil

OUT = '/tmp/claude-0/-home-claude/9f46a888-8a38-562b-887d-ad413187b1aa/scratchpad/porion_isaretleme/gorsel'
os.makedirs(OUT, exist_ok=True)
try:
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
except Exception:
    F = None
W_MM, STEP = 60.0, 0.2
N = int(W_MM / STEP)


def kesit(ct, org, sp, P_ras, duzlem):
    """P_ras merkezli 2B duzlem (RAS mm). Ekran: x saga, y asagi. Aksiyel: x=R->L? radyolojik: hastanin sagi ekranin solu."""
    u = (np.arange(N) - N / 2) * STEP
    A, B = np.meshgrid(u, u)                       # A: ekran yatay, B: ekran dikey (asagi +)
    P = np.asarray(P_ras, float)
    if duzlem == 'aksiyel':                        # yatay: hastanin sagi solda -> RAS x azalir; dikey asagi: arka (y azalir)
        X = np.stack([P[0] - A, P[1] - B, np.full_like(A, P[2])], -1)
    elif duzlem == 'koronal':                      # yatay: R solda; dikey asagi: inferior
        X = np.stack([P[0] - A, np.full_like(A, P[1]), P[2] - B], -1)
    else:                                          # sagital: yatay: on solda (y azalir->arka saga); dikey asagi inferior
        X = np.stack([np.full_like(A, P[0]), P[1] - A, P[2] - B], -1)
    lps = X * [-1, -1, 1]
    ijk = (lps - org) / sp
    return ndi.map_coordinates(ct, [ijk[..., 0], ijk[..., 1], ijk[..., 2]], order=1, cval=-1024)


def pencere(img):
    return (np.clip((img + 200) / 2000.0, 0, 1) * 255).astype(np.uint8)


for d in sys.argv[1:]:
    fo = '%s/%s_porion.png' % (OUT, d)
    if os.path.exists(fo):
        continue
    f2 = '/home/claude/an/out/ali2/%s.json' % d
    J = json.load(open(f2)) if os.path.exists(f2) else {}
    P = J.get('ras') if len(J.get('ras', {})) == 4 else json.load(open('/home/claude/an/out/ali/%s.json' % d)).get('ras', {})
    if not all(k in P for k in ('RPo', 'LPo')):
        print(d, 'ALI noktasi yok, atlandi', flush=True); continue
    try:
        hacim, bilgi = onisle.dicom_hacim(ac(d))
        ct = np.transpose(hacim, (2, 1, 0)).astype(np.float32); del hacim
        org = np.array(bilgi['origin'], float)
        sp = np.array([bilgi['PixelSpacing'][0], bilgi['PixelSpacing'][1], bilgi['kesit_araligi']], float)
        tiles = []
        for lab, ad in (('RPo', 'SAG porion (ALI)'), ('LPo', 'SOL porion (ALI)')):
            for dz in ('aksiyel', 'koronal', 'sagital'):
                im = Image.fromarray(pencere(kesit(ct, org, sp, P[lab], dz))).convert('RGB').resize((450, 450), Image.BICUBIC)
                dr = ImageDraw.Draw(im); c = 225
                for a, b in (((c - 40, c), (c - 10, c)), ((c + 10, c), (c + 40, c)), ((c, c - 40), (c, c - 10)), ((c, c + 10), (c, c + 40))):
                    dr.line([a, b], fill=(255, 60, 60), width=2)
                dr.rectangle([0, 0, 450, 26], fill=(0, 0, 0)); dr.text((6, 3), '%s - %s' % (ad, dz.upper()), fill=(255, 230, 0), font=F)
                dr.line([330, 430, 330 + 75, 430], fill=(255, 255, 255), width=3); dr.text((330, 405), '10 mm', fill=(255, 255, 255), font=F)
                tiles.append(im)
        M = Image.new('RGB', (450 * 3, 450 * 2 + 40), (0, 0, 0))
        for i, t in enumerate(tiles):
            M.paste(t, ((i % 3) * 450, 40 + (i // 3) * 450))
        bip = float(np.linalg.norm(np.array(P['RPo']) - P['LPo']))
        ImageDraw.Draw(M).text((8, 10), '%s  -  kirmizi arti = ALI noktasi (dogru mu?)  -  ALI kulak delikleri arasi %.1f mm  -  radyolojik yon: hastanin sagi ekranin solunda' % (d, bip), fill=(255, 255, 255), font=F)
        M.save(fo); print(d, 'TAMAM', flush=True)
    except Exception as e:
        print(d, 'HATA', repr(e), flush=True)
    for x in ('%s/x_%s' % (SP, d), '%s/r_%s' % (SP, d)):
        sil(x)
