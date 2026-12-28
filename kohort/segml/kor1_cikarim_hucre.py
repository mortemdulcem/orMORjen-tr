# KOR SINAV CIKARIMI denek101-200 (0CF §3-§4, EK-3) — 5 kat toplulugu, ek ayar yok. Hucre 0 (Drive) ve hucre 1 (nnunetv2 kurulumu) once calismis olmali.
import os, glob, hashlib, json, subprocess, shutil
import numpy as np, SimpleITK as S
from scipy import ndimage as ndi
KOK = '/content/drive/MyDrive/orbita_nnunet'
K = KOK + '/kor1'
os.environ['nnUNet_results'] = KOK + '/nnUNet_results'
os.environ.setdefault('nnUNet_raw', '/content/nnUNet_raw'); os.environ.setdefault('nnUNet_preprocessed', '/content/nnUNet_preprocessed')
# torch 2.6+: checkpoint bizim kendi dosyamiz (egitimdeki yamanin cikarim karsiligi)
import nnunetv2; d = os.path.dirname(nnunetv2.__file__)
for f in glob.glob(d + '/inference/*.py'):
    t = open(f).read(); u = t.replace("map_location=torch.device('cpu'))", "map_location=torch.device('cpu'), weights_only=False)")
    if u != t: open(f, 'w').write(u)
# 1) kor paketini birlestir ve dogrula
if not os.path.isdir('/content/kor1/imagesTs'):
    h = hashlib.sha256()
    with open('/content/kor1.tar', 'wb') as o:
        for p in sorted(glob.glob(K + '/kor1.tar.[0-9][0-9][0-9]')):
            b = open(p, 'rb').read(); h.update(b); o.write(b)
    assert h.hexdigest() == open(K + '/KOR1.sha256').read().split()[0], 'SHA tutmuyor'
    os.makedirs('/content/kor1', exist_ok=True); subprocess.run(['tar', '-xf', '/content/kor1.tar', '-C', '/content/kor1'], check=True); os.remove('/content/kor1.tar')
M = json.load(open('/content/kor1/manifest_kor.json'))
ana = sorted(v['kod'] for v in M.values() if v.get('durum') == 'TAMAM')
print(len(ana), 'kor denek', flush=True)
# 2) ana kutularda tahmin (yalniz ana kodlar; yedek kutular ayri klasorde bekler)
I1 = '/content/kor1/in_ana'; os.makedirs(I1, exist_ok=True)
for k in ana: shutil.copy(f'/content/kor1/imagesTs/{k}_0000.nii.gz', I1)
P1 = '/content/kor1/pred_ana'
kmt = lambda i, o: ['nnUNetv2_predict', '-i', i, '-o', o, '-d', '501', '-c', '3d_fullres', '-tr', 'nnUNetTrainer_250epochs', '-f', '0', '1', '2', '3', '4', '--continue_prediction']
subprocess.run(kmt(I1, P1), check=True)

def hacim(f):
    im = S.ReadImage(f); return float((S.GetArrayFromImage(im) > 0).sum() * np.prod(im.GetSpacing()) / 1000)
# 3) EK-3: ALI kutusunda < 10 cm3 ise orbita_bul (yedek) kutusunda yeniden
yedek = {v['kod']: v['yedek_kod'] for v in M.values() if v.get('durum') == 'TAMAM' and v.get('yedek_kod')}
tekrar = [k for k in ana if hacim(f'{P1}/{k}.nii.gz') < 10 and k in yedek]
eksik_yedek = [k for k in tekrar if not os.path.exists(f'/content/kor1/imagesTs/{yedek[k]}_0000.nii.gz')]
assert not eksik_yedek, 'YEDEK KUTU GORUNTUSU PAKETTE YOK, Drive kor/ klasorune eklenmeli: %s' % [yedek[k] for k in eksik_yedek]
print('yedek kutu gereken:', tekrar, flush=True)
kullan = {k: (f'{P1}/{k}.nii.gz', f'/content/kor1/labelsRef/{k}.nii.gz') for k in ana}
if tekrar:
    I2, P2 = '/content/kor1/in_yedek', '/content/kor1/pred_yedek'; os.makedirs(I2, exist_ok=True)
    for k in tekrar: shutil.copy(f'/content/kor1/imagesTs/{yedek[k]}_0000.nii.gz', I2)
    subprocess.run(kmt(I2, P2), check=True)
    for k in tekrar: kullan[k] = (f'{P2}/{yedek[k]}.nii.gz', f'/content/kor1/labelsRef/{yedek[k]}.nii.gz')
# 4) taraf atamasi (EK-2): bagli bilesenler; en buyuk iki bilesenin agirlik merkezi sol-sag ayirir, kucukler en yakinina
def taraf(a, sp):
    lab, n = ndi.label(a > 0)
    if n == 0: return np.zeros_like(a, np.uint8)
    sz = ndi.sum(a > 0, lab, range(1, n + 1)); sira = np.argsort(sz)[::-1] + 1
    cm = {i: np.array(ndi.center_of_mass(a > 0, lab, i)) for i in range(1, n + 1)}   # (z,y,x)
    out = np.zeros_like(a, np.uint8)
    if n == 1:
        out[lab == 1] = 1 if cm[1][2] * sp[0] < a.shape[2] * sp[0] / 2 else 2; return out
    A_, B_ = sira[0], sira[1]
    sag, sol = (A_, B_) if cm[A_][2] < cm[B_][2] else (B_, A_)   # LPS: x kucuk = hastanin sagi
    for i in range(1, n + 1):
        hedef = sag if np.linalg.norm((cm[i] - cm[sag]) * sp[::-1]) <= np.linalg.norm((cm[i] - cm[sol]) * sp[::-1]) else sol
        out[lab == i] = 1 if hedef == sag else 2
    return out
satir = []
os.makedirs(K + '/tahmin', exist_ok=True)
for d_, v in M.items():
    if v.get('durum') != 'TAMAM': continue
    k = v['kod']; fp, fr = kullan[k]
    P = S.ReadImage(fp); R = S.ReadImage(fr); sp = np.array(P.GetSpacing()); vox = float(np.prod(sp)) / 1000
    p = taraf(S.GetArrayFromImage(P), sp); r = S.GetArrayFromImage(R)
    o = S.GetImageFromArray(p); o.CopyInformation(P); S.WriteImage(o, f'{K}/tahmin/{k}.nii.gz', True)
    for t, kt in ((1, 'sag'), (2, 'sol')):
        a, b = p == t, r == t
        satir.append(dict(denek=d_, taraf=kt, kutu='yedek' if k in tekrar else 'ana', merkez=v['merkez_kaynak'],
                          dice=round(2 * (a & b).sum() / max(a.sum() + b.sum(), 1), 4),
                          model_cm3=round(a.sum() * vox, 3), ref_cm3=v['ref_hacim_cm3'][kt], ref_kutuda_cm3=round(b.sum() * vox, 3)))
import csv
with open(K + '/kor_sonuc_model.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(satir[0])); w.writeheader(); w.writerows(satir)
D = np.array([s['dice'] for s in satir])
print('satir', len(satir), '| Dice ort', round(D.mean(), 4), 'medyan', round(float(np.median(D)), 4), 'min', D.min(), flush=True)
print('Drive:', K + '/kor_sonuc_model.csv')
