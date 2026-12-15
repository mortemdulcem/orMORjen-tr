# 2026-12-15 kirpma onarimi (ORB_257, ORB_267) - bir kez uygulanir, isaret dosyasi ile.
# 1) duzeltilmis ham dosyalar /content/nnUNet_raw'a kopyalanir (her oturumda; veri.tar eski kirpmayi icerir)
# 2) ilk seferde: bu iki olgu mevcut planla yeniden onislenir ve Drive'daki onislenmis kopyalari degistirilir;
#    eski (hatali veriyle) egitim sonuclari SILINMEZ, adi degistirilir; 5 kat bastan egitilir.
import os, shutil, glob, json
D = KOK + '/duzeltme_2026-12-15'
RAW = '/content/nnUNet_raw/Dataset501_Orbita'
for k in ('ORB_257', 'ORB_267'):
    shutil.copy(f'{D}/{k}_0000.nii.gz', f'{RAW}/imagesTr/{k}_0000.nii.gz')
    shutil.copy(f'{D}/{k}.nii.gz', f'{RAW}/labelsTr/{k}.nii.gz')
print('ham dosyalar duzeltildi')
ISARET = D + '/UYGULANDI.txt'
if not os.path.exists(ISARET):
    from nnunetv2.utilities.plans_handling.plans_handler import PlansManager
    from nnunetv2.preprocessing.preprocessors.default_preprocessor import DefaultPreprocessor
    PP = KOK + '/nnUNet_preprocessed/Dataset501_Orbita'
    plans = json.load(open(PP + '/nnUNetPlans.json')); dj = json.load(open(PP + '/dataset.json'))
    pm = PlansManager(plans); cm = pm.get_configuration('3d_fullres')
    hedef = PP + '/' + cm.data_identifier
    pre = DefaultPreprocessor(verbose=False)
    for k in ('ORB_257', 'ORB_267'):
        for f in glob.glob(f'{hedef}/{k}.*') + glob.glob(f'{hedef}/{k}_seg.npy'):
            os.rename(f, f + '.eski_kirpma')
        pre.run_case_save(f'{hedef}/{k}', [f'{RAW}/imagesTr/{k}_0000.nii.gz'], f'{RAW}/labelsTr/{k}.nii.gz', pm, cm, dj)
        shutil.copy(f'{RAW}/labelsTr/{k}.nii.gz', f'{PP}/gt_segmentations/{k}.nii.gz')
        print(k, 'yeniden onislendi:', sorted(os.path.basename(x) for x in glob.glob(f'{hedef}/{k}*')))
    R = KOK + '/nnUNet_results/Dataset501_Orbita/nnUNetTrainer_250epochs__nnUNetPlans__3d_fullres'
    if os.path.exists(R):
        os.rename(R, R + '_ESKI_kirpma_hatali_2026-12-15')
        print('eski sonuclar saklandi:', R + '_ESKI_kirpma_hatali_2026-12-15')
    open(ISARET, 'w').write('uygulandi\n')
    print('ONARIM TAMAM - 5 kat bastan egitilecek')
else:
    print('onarim daha once uygulanmis')
