# 0CR — ÖN KAYIT: adli raporlamaya yönelik ek analizler

**Tarih:** 2026-12-23 (hesaptan ÖNCE yazıldı ve commit edildi)
**Araştırmacı talimatı:** "TAM YAP HEPSİNİ İŞTE" (derin araştırma raporundaki önerilerin tümü)
**Veri:** `kohort393_43parametre.csv` + `Ham_veri_400_denek.csv` (cinsiyet, yaş). 393 birey (196 E, 197 K).
Hiçbir olgu değerine bakılarak dışlanmaz; eksik değeri olan olgu yalnız o analizden düşer ve sayısı yazılır.
**Tohum:** 20261223. **Modeller (değişmez, 0CK):**
- LDA6: hacimK_sol, OW_sol, kal_sup_sol, kal_inf_sol, APalan_sol, OH_sag (eşit önsel)
- LR7: LDA6 + derinlik_sag (lojistik, 1 = erkek)

Bu analizler keşfedicidir; mevcut ana sonuçların (0CK, 0CP) yerine geçmez, onları değiştirmez.

## A1 — Sonsal olasılık eşiği–kapsayıcılık
LOO olasılıklarıyla (LDA6 yeniden hesaplanır; LR7 `loo_olasilik_LR.npy`) eşik t = 0,50; 0,55; …; 0,95.
Birey, max(p, 1−p) ≥ t ise sınıflanır. Her eşikte: sınıflanan oran, doğruluk, E ve K doğruluğu,
cinsiyet yanlılığı (E − K doğruluk), sınıflananlar içinde E oranı.
Aralıklar: [0,50–0,75), [0,75–0,85), [0,85–0,95), [0,95–1] için ayrı doğruluk (Avent 2022).
%95 doğruluk için gereken en küçük eşik (Jerković 2020), 0,50–0,99 arası 0,01 adımla.

## A2 — Kalibrasyon
LOO olasılıkları için: Brier skoru, kalibrasyon kesişimi ve eğimi (y ~ logit(p) lojistik regresyon),
eşit sayılı 10 dilimde gözlenen/beklenen. LR7 için 1000 bootstrap ile Harrell optimizm düzeltmeli AUC ve Brier
(değişkenler sabit, seçim tekrarlanmaz).

## A3 — Olabilirlik oranı
Eşit önselde LR = p/(1−p) (LOO). log10 LR dağılımı (Tippett), Cllr, yanıltıcı kanıt oranı
(E'de LR<1, K'de LR>1), güçlü yanıltıcı kanıt (|log10 LR|>1 yanlış yönde).
48 tek değişkenli fonksiyon için `tez_tek_degiskenli_48.csv` duyarlılık/özgüllüğünden LR+, LR−, DOR.

## A4 — Ölçüm hatası duyarlılık simülasyonu
LDA6 tüm örneklemde kurulur ve SABİT tutulur. Her değişkene ortalamanın %1, %2,5, %5, %10'u
standart sapmalı Gauss gürültüsü eklenir (göreli teknik ölçüm hatası senaryoları; gözlemci verisi DEĞİLDİR).
500 tekrar. Doğruluk, ≥0,95 kapsayıcılık ve doğruluk; tekrarların ortalaması ve %2,5–97,5 yüzdelikleri.

## A5 — Parçalı kalıntı alt-modelleri
Her set için tüm değişkenlerle (seçim yok) LDA, LOO doğruluk, E/K, AUC, ≥0,95 kapsayıcılık/doğruluk:
(a) yalnız sağ: OW, OH, derinlik, hacimK, APalan, APcevre, kal_sup, kal_inf, kal_med, kal_lat (_sag)
(b) yalnız sol: aynısı (_sol)
(c) apertür: OW_ort, OH_ort, APalan_ort, APcevre_ort
(d) kenar kalınlıkları: kal_sup_ort, kal_inf_ort, kal_med_ort, kal_lat_ort
(e) mesafeler: IOD_mf, IOD_d, BOW_ek, BOW_fmo
(f) hacimsiz (kuru kemikte ölçülebilir): OW_ort, OH_ort, derinlik_ort, APalan_ort, APcevre_ort, kal_*_ort, IOD_mf, IOD_d, BOW_ek, BOW_fmo

## A6 — Tekrarlı eğitim/test doğrulaması
200 tekrar, cinsiyete göre tabakalı %70/%30. (i) LDA6 eğitimde kurulur, testte sınanır.
(ii) İç içe: eğitimde ileri aşamalı seçim (Wilks, giriş p<0,05, en çok 10 adım) 43 parametre içinden
(sağ, sol, ortalama, IOD, BOW; AI ve centroid hariç), testte sınanır. Test doğruluğu ortalaması ve %2,5–97,5.

## A7 — Yaşa koşullu model
LR7 + yaş + (7 değişken × yaş) etkileşimleri; olabilirlik oranı testi (etkileşimli ve etkileşimsiz).
Yaş eklenmiş (etkileşimsiz) modelin LOO doğruluğu yaş gruplarına göre (18–24, 25–44, 45–65).

## A8 — Allometri düzeltmeli biçim
`p39_procrustes_koordinat.csv` (12 landmark, GPA) ve `p38_40_42_CS_PC.csv` (centroid).
Cinsiyet içi havuzlanmış regresyonla biçim ~ log CS; artıklar = allometriden arındırılmış biçim.
LDA LOO: yalnız log CS; biçim (ilk 10 TB); allometri düzeltilmiş biçim (ilk 10 TB); form (biçim TB + log CS).
Cinsiyet × log CS etkileşimi: kalıntı permütasyonu (indirgenmiş model: biçim ~ log CS + cinsiyet), 999 permütasyon.

## A9 — Modülerlik (kovaryans oranı, CR; Adams 2016)
Procrustes koordinatlarıyla, iki a priori bölümleme:
H_a: medial (d, mf; iki taraf) ve lateral-dikey (fmo, ek, mso, o; iki taraf)
H_b: üst (mf, fmo, mso) ve alt (d, ek, o), iki taraf birlikte
Landmark atamasının 999 rastgele permütasyonu (aynı modül büyüklükleri); p = CR_perm ≤ CR_gözlenen oranı.
Tüm örneklem ve cinsiyet ayrı.

## A10 — Önsel olasılık duyarlılığı
LOO LR'leriyle P(E) = 0,30; 0,50; 0,70 önsellerinde sonsal olasılık; 0,5 kesimde doğruluk ve ≥0,95 kapsayıcılık.

## A11 — Etiketsiz karışım modeli
LDA6 diskriminant skoru üzerinde 2 bileşenli Gauss karışımı (cinsiyet kullanılmadan); bileşenlerin
cinsiyetle uyumu (en iyi etiketleme doğruluğu).

## Yapılamayanlar (veri yok)
Gözlemci içi/arası TEM-ICC: araştırmacının 30–40 BT'yi yeniden ölçmesi gerekir. Supraorbital çıkıntı,
optik kanal, SOF, orbital açılar: yeni landmark gerekir. MorphoPASSE: morfolojik skor yok.
