# ÖN KAYIT 0CK — Tez §3.10: cinsiyete göre karşılaştırma ve cinsiyet tahmini (H₁, H₂, H₄)

**Tarih:** 2026-12-21 · Araştırmacı: "makine öğrenmesini şu an bırak, tezi yazalım". Yöntem tez §3.10'da yazılı olandır; bu belge yalnızca onu sayısal ayrıntıyla sabitler. Sonuç görülmeden yazıldı. Makine öğrenmesi yok (0CC).

## 1. Veri
0CG kilitli tablosu (97d44dce…), 393 birey; cinsiyet `etiket/denek_cinsiyet_kurali.csv` (1–200 E, 201–400 K). Birincil analiz n=393; duyarlılık analizi kalite işaretli 10 birey çıkarılarak (n=383).
Yaş bilgisi tabloda yok → §3.10.1'deki yaş korelasyonu ve kovaryans analizi bu adımda **yapılamaz**; araştırmacıdan yaş istenecek.

## 2. H₁ — tek değişkenli karşılaştırma (§3.10.1)
Değişkenler: OW, OH, derinlik, hacimK, OI, APalan, APcevre, kal_sup/inf/med/lat (sağ ve sol), IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid, 7 işaretli asimetri indeksi, PC1–PC3.
- Her cinsiyette Shapiro–Wilk; Levene.
- İki grupta da normal (p≥0,05) → bağımsız örneklem t (Levene p<0,05 ise Welch); değilse Mann–Whitney U.
- Etki: Cohen d ve %95 GA (normal yaklaşım).
- Çoklu karşılaştırma: Benjamini–Hochberg; düzeltilmiş ve düzeltilmemiş p birlikte.
- Sunum: normal olanlar ort ± SS, olmayanlar medyan (min–maks).

## 3. H₂ — cinsiyet tahmini (§3.10.2)
- **Tek değişkenli:** her H₁ değişkeni (AI ve PC hariç) için diskriminant fonksiyonu (katsayı, sabit, grup merkezleri, kesim noktası = merkezlerin orta noktası), leave-one-out doğruluk (toplam/K/E); ROC AUC (%95 GA, DeLong yerine 2000 bootstrap), Youden kesim noktası.
- **Çok değişkenli:** aday havuzu = sağ, sol ve tek ölçüler (OW, OH, derinlik, hacimK, APalan, APcevre, kal_* sağ/sol; IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid). Aşamalı LDA, Wilks lambda, giriş F olasılığı 0,05, çıkış 0,10 (SPSS varsayılanı). Box M, tolerans ve VIF raporlanır. LOO doğruluk (toplam/K/E); posterior ≥0,95 eşiği ile karar oranı ve doğruluğu.
- **İkili lojistik regresyon:** aynı havuz, ileri aşamalı (Wald, giriş 0,05 / çıkış 0,10); OR ve %95 GA; LOO doğruluk.

## 4. H₄ — biçimde cinsiyet farkı
- Procrustes koordinatlarında (0CG GPA) cinsiyet ortalamaları arasındaki Procrustes uzaklığı; anlamlılık 10 000 permütasyonla (cinsiyet etiketleri karıştırılarak).
- Procrustes ANOVA (biçim ~ cinsiyet; Goodall F, permütasyonla p).
- Allometri: biçim ~ log(centroid) + cinsiyet; cinsiyet etkisi büyüklük düzeltilmiş olarak ayrıca (permütasyon).
- Biçim koordinatlarından (PC1–PC10) LDA, LOO doğruluk.

## 5. Çıktılar
`tez_H1_cinsiyet_karsilastirma.csv`, `tez_H2_tek_degiskenli.csv`, `tez_H2_cok_degiskenli.md`, `tez_H4_bicim.csv`. Sonuç sonrası değişiklik yapılmaz; yapılırsa ayrı yazılır.

## 6. Kilit
SHA-256 (§1–5): 346b0d36f77c19855da84134066d325f92832fdc811d5b56a8a9fe291d6f11de (2026-12-21 13:44, hesaplamadan önce).

## 7. Sonuç (kilitten sonra; kural değiştirilmedi)
n = 393 (E 196, K 197). Dosyalar: `tez_H1_cinsiyet_karsilastirma.csv`, `tez_H2_tek_degiskenli.csv`, `tez_H2_cok_degiskenli.md`, `tez_H4_bicim.csv`.
- **H₁:** kenar kalınlığının inferior, medial, lateral bölgeleri ile (BH sonrası) AI_OH, AI_derinlik, AI_hacim, AI_APalan, AI_APcevre dışında tüm değişkenler cinsiyete göre farklı. En büyük etki hacimK (d = 1,51 / 1,54), OW_sol (1,25), BOW_ek (1,09), BOW_fmo (1,02), centroid (0,99). Kadınlarda büyük: OI, kal_sup, PC1, PC3.
- **H₂ tek değişkenli:** en iyi hacimK_sol (LOO %76,8; AUC 0,86), hacimK_sag (%75,8), OW_sol (%75,3), BOW_ek (%73,8).
- **H₂ çok değişkenli:** aşamalı LDA 6 değişken (hacimK_sol, OW_sol, kal_sup_sol, kal_inf_sol, APalan_sol, OH_sag), Wilks 0,549; LOO %80,9 (E %79,6, K %82,2); posterior ≥0,95 ile karar oranı %24,9, doğruluk %96,9. Box M p = 1,5×10⁻⁵ (kovaryans homojenliği varsayımı karşılanmıyor). Lojistik regresyon 7 değişken, LOO %81,4 (E %81,1, K %81,7).
- **H₄:** cinsiyet ortalama biçimleri arası Procrustes uzaklığı 0,0243, p < 0,001 (10 000 permütasyon); Goodall F 23,39, cinsiyet biçim varyansının %5,6'sı; büyüklük (log centroid) düzeltildikten sonra da anlamlı (p < 0,001); PC1–10 ile LDA LOO %80,4.
- Yaş verisi olmadığı için yaş analizleri yapılmadı.

## 8. Ek ön kayıt — yaş (2026-12-21, yaş analizi sonucu görülmeden)
Yaş ve cinsiyet her deneğin kendi DICOM başlığından (PatientAge, PatientSex) okundu: `etiket/denek_cinsiyet_yas_dicom.csv` (isim/TC yok). 400/400 denekte cinsiyet §1 kuralıyla birebir aynı; yaş 18–65.
Tez §3.10.1 uyarınca:
1. Yaşın cinsiyete göre karşılaştırılması (t ya da Mann–Whitney).
2. H₁ değişkenleriyle yaşın korelasyonu (Pearson; normal dağılmayanlarda Spearman), her cinsiyette ayrı ve birlikte; BH düzeltmesi.
3. Yaşla ilişkili bulunan (BH q<0,05) parametrelerde kovaryans analizi: parametre ~ cinsiyet + yaş; cinsiyet etkisinin yaş düzeltilmiş anlamlılığı.
4. Çok değişkenli modellere yaş ortak değişken olarak eklenmez (cinsiyet tahmini uygulamada yaşı bilinmeyen bireyde yapılır); yaşın modele eklenmesinin LOO doğruluğunu değiştirip değiştirmediği yalnız raporlanır.

## 9. Yaş sonuçları (kilitten sonra)
Yaş: 42,2 ± 14,5 (E 41,7, K 42,6; Mann–Whitney p=0,51). BH q<0,05 yaşla ilişkili: hacim sağ/sol (r=0,16), superior kalınlık sağ/sol (−0,17/−0,16), lateral kalınlık sağ/sol (−0,40/−0,42), IOD_mf (0,16). ANCOVA: lateral kalınlık sol dışında cinsiyet farkı yaş düzeltmesinden sonra da anlamlı. Yaşın LDA'ya eklenmesi LOO doğruluğunu değiştirmedi (%80,9).
Ek (betimleyici, ön kayıt dışı): literatürdeki 29 kesim ölçütünün (Genel Bilgiler Tablo 2.8 + Can 2022) 393 bireyde doğruluğu `literatur_kesim_dogrulugu_393.csv`: %38,9–73,5.
