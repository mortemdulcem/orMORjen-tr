# 0CE — SONUÇ: sistematik kayma düzeltmesi hatta EKLENMEDİ

Tarih: 2026-12-06 · Ön kayıt: `ON_KAYIT_0CE_landmark_duzeltmesi.md` (commit f5bb1c8).
Dondurulmuş düzeltme: `lmduz_dhat_DONMUS.json` (sha 456ac370…), kör kümeye bakılmadan işlendi.

## 1. Eğitim, 5 katlı CV (n = 134)
Denek düzeyinde ortalama hata, mm.

| nokta | taban | düzeltilmiş | iyileşme | %95 GA | p (Holm) | tek-denek çıkarma | hüküm |
|---|---|---|---|---|---|---|---|
| mso | 2,006 | 1,962 | +0,044 | [0,004; 0,083] | 0,035 | 134/134 | aday |
| fmo | 1,914 | 1,767 | +0,147 | [0,065; 0,225] | 0,004 | 134/134 | aday |
| ek | 2,142 | 1,932 | +0,209 | [0,116; 0,301] | 0,00017 | 134/134 | aday |
| o | 1,544 | 1,535 | +0,009 | [−0,011; 0,028] | 0,29 | 0/134 | değişmez |
| d | 2,135 | 2,101 | +0,034 | [−0,009; 0,077] | 0,29 | 0/134 | değişmez |
| mf | 2,349 | 2,316 | +0,033 | [−0,006; 0,073] | 0,29 | 0/134 | değişmez |
| apex | 4,307 | 4,119 | +0,187 | [0,063; 0,312] | 0,023 | 134/134 | aday |

Not: Tek-denek çıkarma sınamasında Holm'suz p < 0,05 kullanıldı. Hüküm değişmez, çünkü adaylar §2'de zaten reddedildi.

## 2. Kör 101–150 (ikincil, saf değil; n = 49, denek113 otomatik sonuç yok)

| nokta | taban | düzeltilmiş | iyileşme | %95 GA | p |
|---|---|---|---|---|---|
| mso | 2,518 | 2,925 | **−0,407** | [−0,43; −0,38] | 1,2e−9 |
| fmo | 3,277 | 3,544 | **−0,267** | [−0,41; −0,11] | 0,0024 |
| ek | 2,955 | 3,600 | **−0,645** | [−0,75; −0,54] | 2,3e−12 |
| o | 1,768 | 1,956 | −0,187 | [−0,20; −0,17] | 1,2e−9 |
| d | 4,500 | 4,315 | +0,185 | [0,12; 0,25] | 5,1e−6 |
| mf | 3,897 | 3,877 | +0,021 | [−0,05; 0,09] | 0,63 |
| apex | 5,038 | 5,210 | −0,173 | [−0,36; 0,02] | 0,075 |

§4 ret kuralı uyarınca: **mso, fmo ve ek kör kümede anlamlı kötüleşti, hatta eklenmez.** apex iyileşmedi
(p = 0,075, yön kötü), o da hatta eklenmez. d kör kümede iyileşti ama eğitimde aday değildi;
sonradan seçilmez (§0.12). **Hat değişmedi.**

## 3. Neden — çapa etkisi (kendi tasarım hatam)
Eğitimdeki "araştırmacı noktası", araştırmacının **kendisine gösterilen otomatik noktayı** düzeltmesidir.
Doğru bulduğu noktayı yerinde bırakır. Eğitim denekleri **eski hat sürümünün** çıktısıyla düzeltildi.
Öğrenilen kayma büyük ölçüde gerçek hatayı değil, **eski hat ile bugünkü hat arasındaki farkı** ölçtü.
Kör kümede ise araştırmacı **bugünkü hattın** çıktısını düzeltti. Bu yüzden aynı kayma tersine işledi:
mso'da öğrenilen 0,43 mm'lik kayma, hatayı neredeyse tam 0,41 mm artırdı.

Ön kayıtta bu tuzak öngörülmedi. `oto-elle-karsilastirma` skill'indeki "çapalı / bağımsız referans" ayrımı
burada uygulanmalıydı. **Ders:** düzeltmelerden öğrenme yalnız **aynı hat sürümünün** çıktısına yapılan
düzeltmelerle yapılabilir.

## 4. Ne yapılabilir (yeni ön kayıt gerekir)
- Bugünkü hat sürümünün çıktısına yapılmış düzeltmeler yalnız kör kümelerde var (101–150, 151+).
  Kör kümeden öğrenmek kör testi bozar.
- Geçerli yol, araştırmacının **eğitim deneklerinden** bir alt kümeyi bugünkü hattın çıktısı üzerinden
  yeniden düzeltmesidir. Bu, araştırmacının kararıdır.
- Asıl iyileştirme potansiyeli segmentasyon modelindedir: Colab, makale (ayrı plan).
