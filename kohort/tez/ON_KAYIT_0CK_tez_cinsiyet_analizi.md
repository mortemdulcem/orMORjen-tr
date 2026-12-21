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
