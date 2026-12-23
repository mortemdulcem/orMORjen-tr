# ÖN KAYIT 0CM — Duyarlılık analizi: standart tanımlı noktalarla sınırlı modeller

**Tarih:** 2026-12-23 · Araştırmacı: "yap onları önce" (Tartışma'dan önce ad hoc noktalara duyarlılık). Sonuç görülmeden yazıldı. Makine öğrenmesi yok (0CC). Ana analizler 0CK'de kilitli; bu belge onları değiştirmez, yanına duyarlılık analizi ekler.

## 0. Gerekçe
Superior kenar orta noktası (mso) ve orbita apeksi standart kraniyometri kılavuzlarında tanımlı değildir (Genel Bilgiler nokta atlası: "genişletilmiş (ad hoc)"). Kenar kalınlığı yöntemi orbitaya özgü doğrulanmamıştır. Soru: ana sonuçlar (H₂ çok değişkenli, H₄) bu nokta ve ölçümler çıkarıldığında korunuyor mu?

## 1. Veri
0CG kilitli tablosu, 393 birey (`kohort393_43parametre.csv`); cinsiyet 1–200 E, 201–400 K. Kalite işaretli bireyler çıkarılmaz (birincil analizle aynı). Yaş modele girmez (0CK §4 ile aynı).

## 2. Sadakat koşulu (hesaplamadan önce)
Yeniden yazılan aşamalı LDA kodu önce 0CK aday havuzunda koşturulur ve ana sonucu **birebir** üretmelidir: aynı 6 değişken (hacimK_sol, OW_sol, kal_sup_sol, kal_inf_sol, APalan_sol, OH_sag), Wilks λ 0,549 (±0,001), LOO %80,9. GM kodu 12 noktada Procrustes uzaklığı 0,0243'ü (±0,0001) üretmelidir. Üretmezse duyarlılık analizi koşturulmaz, fark araştırmacıya bildirilir.

## 3. Modeller
**S1 — ad hoc nokta ve doğrulanmamış yöntem çıkarılmış:** aday havuzu = OW (sağ/sol), hacimK (sağ/sol), APalan (sağ/sol), APcevre (sağ/sol), IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid₁₀ (10 standart noktadan yeniden hesaplanan centroid büyüklüğü). Çıkarılanlar: OH ve OI (mso), derinlik (apeks), kal_* (doğrulanmamış yöntem), 12 noktalı centroid (mso içerir).
**S2 — yalnız landmark/kontur ölçüleri:** S1'den hacimK de çıkarılır (segmentasyonun arka sınırı apekse göre konur).
Her ikisinde: aşamalı LDA (Wilks, giriş F olasılığı 0,05, çıkış 0,10), LOO doğruluk (toplam/E/K), Wilks λ; ileri aşamalı ikili lojistik regresyon (Wald, giriş 0,05, çıkış 0,10), LOO doğruluk.
**G10 — biçim 10 standart noktayla:** d, mf, fmo, ek, o (sağ/sol). GPA; cinsiyet ortalamaları arası Procrustes uzaklığı, 10 000 permütasyon (tohum 20261223); Goodall F ve cinsiyetin açıkladığı biçim varyansı oranı, aynı permütasyonla p; PC1–PC10 üzerinde LDA, LOO doğruluk.

## 4. Raporlama ve yorum kuralı
Ana model ile S1, S2, G10 tek tabloda yan yana. Önceden sabitlenen yorum: LOO doğruluğu ana modelden en çok 3 puan düşükse ve permütasyon p<0,05 korunuyorsa "sonuç ad hoc noktalara bağlı değildir" denir; daha büyük düşüş olduğu gibi raporlanır. Sonuç görüldükten sonra model, havuz ya da eşik değiştirilmez.

## 5. Çıktılar
`tez_duyarlilik_0CM.csv`, Bulgular'a "Duyarlılık analizi: standart tanımlı noktalarla sınırlı modeller" alt bölümü.

---
## 6. SONUÇ (2026-12-23, ön kayıt kilitlendikten sonra; §1–5 değiştirilmedi)
**Sadakat:** yeniden yazılan kod ana modeli üretti — aynı 6 değişken, Wilks 0,548 (kayıtlı 0,549; ±0,001 içinde), LOO %80,9; lojistik 7 değişken, %81,4. GM 12 nokta: Procrustes uzaklığı 0,0243, Goodall F 23,39, PC1–10 LOO %80,4.
| model | LDA değişken | Wilks | LDA LOO (E/K) | LR LOO |
|---|---|---|---|---|
| Ana | 6 | 0,548 | 80,9 (79,6/82,2) | 81,4 |
| S1 | 4 (hacimK_sol, OW_sol, APalan_sol, OW_sag) | 0,579 | 80,9 (78,6/83,2) | 81,2 |
| S2 | 5 | 0,674 | 74,0 (72,4/75,6) | 74,0 |
G10 (10 nokta): Procrustes uzaklığı 0,0224 (p<0,001), Goodall F 22,58 (p<0,001), cinsiyet varyansı %5,46, PC1–10 LOO %78,6 (12 noktada %80,4).
**Önceden sabitlenen kurala göre hüküm:** S1 (düşüş 0,0 puan) ve G10 (1,8 puan, p korunuyor) → sonuç ad hoc noktalara ve kalınlık ölçümüne bağlı değildir. S2 6,9 puan düşüş → olduğu gibi raporlandı (hacim çıkarılınca doğruluk düşer).
Dosyalar: `tez_duyarlilik_0CM.csv`, `tez_duyarlilik_0CM_bicim.csv`. Bulgular §4.10, Tablo 4.14.
