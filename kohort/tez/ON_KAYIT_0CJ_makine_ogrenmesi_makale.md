# ÖN KAYIT 0CJ — Makale için cinsiyet sınıflandırması (makine öğrenmesi)

**Tarih:** 2026-12-21 · Araştırmacı: "belli olursa makine öğrenmesi nasıl yapacaz makale için" ve "ilk 200 erkek 300-400 kadın". Kural 0CC gereği bu analiz **tezde yer almaz**, yalnız makale içindir. Sonuç görülmeden yazıldı.

## 1. Etiket ve kümeler
`etiket/denek_cinsiyet_kurali.csv`: denek1–200 erkek, denek201–400 kadın (2026-12-21 güncellemesi).
- **Eğitim kümesi:** denek1–100 ve denek201–300 (0CG analiz kümesinden; 199 birey).
- **Dış test kümesi:** denek101–200 ve denek301–400 (194 birey). Bu kümeler daha önce hiçbir modelin eğitiminde ya da ayarında kullanılmadı ve bu analizde de yalnızca son değerlendirmede bir kez kullanılır.

## 2. Özellik setleri
- **A (ölçüler):** OW, OH, derinlik, hacimK, OI, APalan, APcevre, kal_sup, kal_inf, kal_med, kal_lat (sağ ve sol), IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid. Asimetri indeksleri girmez (sağ–sol ölçülerden türetilmiş).
- **B (biçim):** 36 Procrustes koordinatı; GPA yalnızca eğitim kümesinde yapılır, test bireyleri eğitim ortalamasına hizalanır (sızıntı olmasın). Centroid girmez.
- **C:** A + B.
Eksik değer: eğitim medyanıyla doldurulur (yalnız eğitimden öğrenilir).

## 3. Modeller
Lineer diskriminant analizi, lojistik regresyon (L2), destek vektör makinesi (RBF), rastgele orman. Hepsi standartlaştırma + model boru hattında.

## 4. Değerlendirme
- Eğitim kümesinde iç içe çapraz doğrulama: dış 10 kat × 5 tekrar, iç 5 kat hiperparametre seçimi. Ölçütler: doğruluk, erkekte/kadında doğruluk, AUC.
- **Birincil model önceden seçilir:** her özellik setinde iç içe CV AUC'si en yüksek model; yalnızca o model eğitim kümesinin tamamında yeniden eğitilip dış teste **bir kez** uygulanır. (Tüm modellerin dış test sonucu da ikincil olarak raporlanır.)
- Dış testte: doğruluk, erkekte/kadında doğruluk, AUC (bootstrap %95 GA, 2000), P ≥ 0,95 ya da ≤ 0,05 eşiğinde karar oranı ve o kararların doğruluğu.
- Karşılaştırma: 0CI'daki literatür formüllerinin aynı dış testteki doğruluğu.

## 5. Yapılmayan
Sonuç görüldükten sonra özellik, model ya da eşik değiştirilmez; değiştirilirse keşifsel diye ayrı raporlanır.

## 6. Kilit
SHA-256 (§1–5): 0d7cb40ec8e7a3179e809bf979c3be06da10bad58a01a2e25a7830821612fca5 (2026-12-21 13:19, hesaplamadan önce).

## 7. Sonuç (kilitten sonra; kural değiştirilmedi)
Eğitim 199 (E 100, K 99), dış test 194 (E 96, K 98). Tam tablo: `ml_0CJ_sonuc.csv`.

**Birincil modeller (her sette CV AUC'si en yüksek):**

| Set | Model | CV AUC | Dış test AUC (%95 GA) | Doğruluk | Erkekte | Kadında |
|---|---|---|---|---|---|---|
| A ölçüler | LDA | 0,891 | 0,845 (0,788–0,897) | %76,8 | %67,7 | %85,7 |
| B biçim | RF | 0,946 | 0,822 (0,764–0,879) | %74,2 | %67,7 | %80,6 |
| **C ölçü + biçim** | **SVM** | **0,959** | **0,922 (0,882–0,958)** | **%84,5** | **%78,1** | **%90,8** |

C-SVM'de olasılığı ≥0,95 ya da ≤0,05 olan (kesin karar) oran %37,1, bu kararların doğruluğu %95,8.
Literatür formülleri (0CI) en iyi %66,3 doğruluk.

**Dikkat:** B (biçim) setinde iç CV ile dış test arasında belirgin düşüş var (AUC 0,90–0,95 → 0,76–0,86; erkekler %33–68). Eğitim (1–100, 201–300) ve test (101–200, 301–400) kümelerinin landmarkları farklı düzeltme turlarından geliyor; biçim modeli bu tur farkına duyarlı olabilir. Makalede sınırlılık olarak yazılmalı; yorum için araştırmacıya soruldu.
