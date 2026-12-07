# 0CF — ÖN KAYIT: orbita kavitesi segmentasyon modeli (nnU-Net, Colab) — MAKALE

Tarih: 2026-12-06 (TRT) · **Eğitimden ve herhangi bir model çıktısından ÖNCE yazıldı.**
Dayanak: araştırmacı talimatı 2026-12-06 12:27 ("ikinci yol makalem için önemli") ve 12:30 ("ikinci iş için colabı kullan").
Kapsam: **yalnız makale.** Tez verisi araştırmacının kendi ölçümleridir (`0CC`).

## 1. Veri
- **Eğitim (189 denek):** 1–100 ve 201–300 içinde `egitim/<d>/<d>_Segmentation.seg.nrrd` dosyası
  olan denekler. Bu dosyalar araştırmacının onayladığı segmentasyonlardır (etiket 1 = sağ, 2 = sol).
  Taraf başına 366 orbitanın 27'si otomatik maskeyle aynı (|fark| < 0,01 cm³), yani kabul edilmiş.
  Etiket, araştırmacının onayıdır.
- **Kişi sızıntısı:** Aynı kişi (pilot = denek) aynı kata konur (`0BQ` `AYNI_KISI`).
  Mükerrer denek251 ve denek249 aynı kata konur.
- **Kör sınav:** Araştırmacının segmentasyon içeren kör düzeltmeleri (101–150 ve sonrası).
  Bunlar **hiçbir aşamada** eğitime, ayara ya da model seçimine girmez.
- **Kimlik:** BT'ler yalnız piksel verisiyle (NIfTI) çıkar; DICOM başlığı, ad, TC ve doğum tarihi taşınmaz.

## 2. Girdi kırpması (tek ayar)
- **ROI merkezi:** `bul.orbita_bul` ile bulunan iki orbita merkezinin orta noktası.
  Aynı işlem çıkarımda da (kör denek) uygulanır; etikete bakılmaz.
- **Kutu:** sol–sağ 130 mm × ön–arka 110 mm × üst–alt 90 mm. Kutu bu merkeze göre ön tarafa kaydırılmaz.
- Özgün voksel aralığı korunur; yeniden örneklemeyi nnU-Net kendisi yapar.
- Etiketin kutu dışına taşan vokseli olan denek sayısı raporlanır.
  Bu denekler dışlanmaz; taşan kısım kesilir ve kaydedilir.

## 3. Model
- nnU-Net v2, `3d_fullres` yapılandırması. Planlama ve önişleme nnU-Net varsayılanlarıyla yapılır.
- Eğitim, Colab'ın 12 saatlik oturum sınırı nedeniyle `nnUNetTrainer_250epochs` ile yapılır.
- 5 katlı çapraz doğrulamada kat = SHA-256(kişi) mod 5 (`0BQ` §3). Elle `splits_final.json` yazılır.
- **Kör sınav için model:** 5 kat modelinin topluluğu (nnU-Net varsayılan çıkarımı). Ek ayar yapılmaz.

## 4. Sonuçlar
**Birincil (kör küme):** Orbita başına Dice ve hacim farkı (model − araştırmacı segmentasyonu), cm³.
**Karşılaştırma:** bugünkü otomatik hattın maskesi (`0BY` Y kuralı), aynı kör denekler, aynı referans.

**Kabul (`tez-kabul-sinamasi`, denek düzeyinde, iki tarafın ortalaması):**
model, hattan **daha iyi** sayılırsa şu iki koşulun ikisi de sağlanmalıdır:
- |hacim farkı|: Wilcoxon p < 0,05, yön iyileşme, denek düzeyinde bootstrap %95 GA alt sınırı > 0
  ve tek-denek çıkarma sınamasında ≥ n−1.
- Dice: aynı üç koşul.

**İkincil:**
- eğitim CV Dice'ı ve hacim farkı;
- "hacim bandı" RED'i alan kör deneklerde (151, 162 gibi) model hacmi.

## 5. Bilinen sınırlılık
- Etiketler otomatik maskeye çapalı düzeltmelerdir (`0CE` §3). Model araştırmacının **onayladığı**
  segmentasyonu öğrenir; bağımsız elle çizimi öğrenmez.
- Kör kümede de referans aynı türdendir, yani çapalıdır. Bu durum makalede yazılır.

## EK-1 (2026-12-06, veri hazırlığında; hiçbir model eğitilmeden ve çıktı görülmeden)
İlk deneme kırpmasında denek262'de etiketin %39'u kutu dışında kaldı. `bul.orbita_bul` merkezi bu
denekte 35–50 mm aşağıda (maksiller sinüs düzeyinde) çıktı. Poz sorunu `0BN`'de zaten kayıtlıydı.
- **Yeni merkez:** ALI orbitale orta noktası (`out/ali/<d>.json`, kapı geçtiyse) + sabit ofset (RAS, mm) [−0,3; −12,6; +18,7].
  Ofset, 187 eğitim etiketinin merkezlerinden alınan medyandır.
- **Yedek:** ALI kapısı geçmezse `orbita_bul` orta noktası kullanılır. Çıkarımda da aynı kural uygulanır.
- **Kutu:** sol–sağ yönü 130 mm'den 150 mm'ye çıkarıldı. Etiket genişliği medyanı 98 mm, en çok 111 mm.
  Diğer boyutlar aynı kaldı.
- Kör kümeden hiçbir şey kullanılmadı.

## EK-2 (2026-12-06, veri hazırlığında; model yok)
nnU-Net'in varsayılan ayna artırımı sol–sağ ekseninde de çevirir. Bu yüzden "sağ = 1, sol = 2" etiketleri
yer değiştirirdi. Etiketler tek sınıfa birleştirildi (orbita = 1). Taraf, çıkarımdan sonra bağlı bileşenin
orta hatta göre konumundan atanır. Eğitim `nnUNetTrainer_250epochs` ile, nnunetv2 2.5.1 sürümüyle yapılır.

## EK-3 (2026-12-06, veri hazırlığı bitti; model yok)
- **Hazırlanan:** 189 denek. 11 denekte araştırmacı segmentasyonu yok: 252 ve 271–280.
- **Kırpma merkezi:** 170 denekte ALI, 19 denekte yedek `orbita_bul`.
- **Kutu dışında kalan etiket oranı:** dört denek dışında 0.
  - denek241: %0,4.
  - denek267: %20,6 (yedek merkez).
  - denek257: %96,7. ALI orbitale noktası 80 mm aşağıda çıktı, ama ALI kapısı geçti.
    Kutudaki etiket doğru olduğu için çift tutarlıdır ve eğitimde kalır.
  - denek251: %53,5. Bu denekte etiket BT ile hizalı değil: etiket merkezi, iki yöntemin
    bulduğu orbita merkezinden 30–65 mm uzakta. denek251, denek249'un mükerrer taramasıdır (`0BN`).
    **Bozuk eğitim çifti olduğu için çıkarıldı** (veri bütünlüğü; değere bakılmadı).
- **Çıkarım kuralı (kör sonuçlardan önce sabitlendi):** ALI merkezli kutuda model toplam
  < 10 cm³ orbita bulursa, kutu `orbita_bul` merkeziyle yeniden kurulur ve çıkarım tekrarlanır.
  denek257 türü ALI hatasına karşı yedek budur.
- **Eğitime giren:** 188 denek.

## EK-4 (2026-12-07, eğitim başladı; sonuç yok)
- **Ortam:** Colab Pro, Tesla T4 15 GB, Python 3.13, nnunetv2 2.5.1 (ön kayıttaki sürüm).
- **Uyum yaması (yöntem sapması DEĞİL):** fold 0 ilk denemede `PolyLRScheduler` içinde
  `TypeError: LRScheduler.__init__() takes from 2 to 3 positional arguments but 4 were given`
  ile durdu. Colab'daki yeni torch, `LRScheduler`'ın `verbose` argümanını kaldırmış.
  nnunetv2'nin `polylr.py` dosyasında `..., -1, False)` çağrısı `..., -1)` yapıldı.
  Kaldırılan argüman `verbose=False` idi, yani yalnız günlük basmayı kapatıyordu; öğrenme oranı
  çizelgesi, ağ, kayıp ve veri aynı. Yama iki deftere kalıcı eklendi.
- **Plan (nnU-Net'in kendi çıktısı):** 3d_fullres; patch 56×160×224; aralık 1,25×0,533×0,533 mm;
  batch 2; 3d_lowres düşürüldü (boyut farkı yok).
- **Fold 0:** 137 eğitim / 51 doğrulama (`splits_final.json`, ön kayıtlı katlar).
  Epoch 0, 2026-12-07 14:47:58 UTC'de başladı.
