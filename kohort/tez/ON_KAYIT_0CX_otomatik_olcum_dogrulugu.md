# ÖN KAYIT 0CX — Otomatik ölçümün kör kümedeki doğruluğu ve otomatik girdiyle cinsiyet sınıflaması (yalnız makale)

**Tarih:** 2026-12-28 · Araştırmacı talimatı: "Başla" (14:25; otomatik ölçüm doğruluğu ve cinsiyet sınıflaması için).
Kural 0CC gereği yalnız makale içindir. Karşılaştırma sonucu hesaplanmadan ve görülmeden yazıldı.
Bu ön kayıtta eşik, ayar ya da yöntem seçimi yoktur; hiçbir sayı kör kümeden türetilmez (0CC §3).

## 1. Kümeler ve kaynaklar
- **Denekler:** kör kümeler denek101–200 ve denek301–400. Yalnız `kohort393_43parametre.csv` içinde olanlar, yani 0CG analiz kümesi.
- **Referans:** araştırmacının ölçümü, yani tez verisi.
  - Parametreler: `kohort393_43parametre.csv`.
  - Noktalar: `landmark12_393.json`.
- **Otomatik ölçüm:** bugünkü donmuş hat (0BY Y kuralı; kapı geçmezse A), `an/out/kohortY/<d>.json` → `olcum`.
  - Kayıt tarihleri: 101–200 için 2026-12-28; 301–400 için 2026-12-13 ve 2026-12-27.
  - 2026-12-12'den sonra hat kodunda değişiklik yok.
  - Bunlar 0CC §4'ün "son yöntemle bir kez yeniden ölçüm" koşusudur.
- **Otomatik noktalar:** özgün BT çerçevesine geri çevrilmiş noktalar, `kor_hat_maske/<d>_ozgun_mrk/`.

## 2. Kapsam (başarısızlık dışlanmaz, sayılır)
Her denek için otomatik sonucun durumu şu dört gruptan biridir:
- (a) tamam;
- (b) altyapı nedeniyle koşulamadı (ALI bellek çökmesi; ALI json yok);
- (c) hat kendisi durdu (`durum` BITTI değil);
- (d) hat bitti ama `red` listesi dolu.

Bu sayılar raporlanır. Birincil doğruluk (a) ve (d) üzerinden, yani hattın sayı ürettiği tüm deneklerde hesaplanır. İkincil olarak yalnız (a) üzerinden de verilir.

## 3. Birincil: parametre doğruluğu
- **Parametreler:** OW, OH, derinlik, hacimK, hacim, OI, APalan, APcevre, kal_sup, kal_inf, kal_med, kal_lat (sağ ve sol), IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid.
- **Ölçütler (parametre başına):**
  - n;
  - yanlılık (otomatik − araştırmacı) ortalaması ve SS'si;
  - Bland–Altman uyum sınırları;
  - ortalama ve medyan mutlak fark;
  - göreli mutlak fark (ortalama mutlak fark / araştırmacı ortalaması, %);
  - ICC(A,1).
- Ölçütler iki kör küme için ayrı ayrı ve birlikte verilir.
- Kabul eşiği yoktur; sonuç betimleyicidir.

## 4. İkincil: nokta doğruluğu
- 12 nokta (d, mf, fmo, ek, mso, o; sağ ve sol) için otomatik ile araştırmacı noktası arasındaki üç boyutlu uzaklık (mm) hesaplanır. Raporlanır: ortalama, medyan, %90'lık dilim, ≤2 mm ve ≤4 mm oranı.
- **Çerçeve denetimi** (önceden yazılı): bir denekte iki nokta kümesinin ağırlık merkezleri arası uzaklık >15 mm ise o denek "çerçeve uyuşmuyor" diye işaretlenir ve listelenir. Nokta özeti işaretsiz deneklerden verilir. Bu durumda Procrustes'le hizalama yapılmaz.

## 5. İkincil: otomatik girdiyle cinsiyet sınıflaması (uçtan uca)
- **Modeller:** 0CJ'nin üç birincil modeli, A-LDA, B-RF ve C-SVM. Her biri 0CJ'nin kendi koduyla yeniden kurulur: aynı özellikler, aynı arama ızgarası, aynı tohumlar, eğitim kümesi 1–100 ve 201–300.
- **Uygulama:** her model kör kümenin otomatik girdisine **bir kez** uygulanır.
  - A: `olcum`.
  - B: otomatik 12 nokta.
  - C: ikisi birlikte.
- **Ölçütler:**
  - doğruluk;
  - erkekte ve kadında doğruluk (101–200 = erkek, 301–400 = kadın; `etiket/denek_cinsiyet_kurali.csv`);
  - AUC, denek düzeyinde bootstrap %95 GA (2000, tohum 0);
  - P ≥ 0,95 ya da ≤ 0,05 kesin karar oranı ve bu kararların doğruluğu.
- **Karşılaştırma:** aynı deneklerde aynı modelin araştırmacı girdisiyle verdiği sonuç.
- Otomatik sonucu olmayan denekler iki biçimde raporlanır: dışarıda bırakılarak ve "karar yok" sayılarak (doğruluğun paydasında).
- Eksik değer 0CJ'deki gibi eğitim medyanıyla doldurulur.

## 6. Bilinen sınırlılık
Referans, otomatik pakete çapalı araştırmacı düzeltmesidir (0CF §5, 0CW). Bu durum otomatik–araştırmacı uyumunu iyimser gösterebilir; makalede yazılır.

## 7. Yapılmayan
Sonuç görüldükten sonra parametre, eşik, model ya da denek seçimi değiştirilmez. Değiştirilirse keşifsel diye ayrı raporlanır.

## 8. Sonuç (kilitten sonra; kural değiştirilmedi) — 2026-12-28
Kilit SHA-256 (§1–7): 9859f895efc3eed0805f6a803d2b132456f19f9b948a243a7e6ed0bb9b2ffefa.

**Kapsam (194 kör denek):**
- (a) tamam: 167.
- (b) altyapı: 14 (13'ü 101–200'de).
- (c) hat durdu: 1 (denek113).
- (d) RED: 12.
- Otomatik sayı üretilen denek: 179 (%92,3).

**Parametre doğruluğu (birlikte, n=179):** tam tablo `oto_olcum_dogrulugu_0CX.csv`.
- **Derinlik:** otomatik yöntem ölçmez (apeks atlas kestirimi; `derinlik_*_not`), n=0.
- **OH:** sağda ICC 0,947, medyan mutlak fark 0.
- **Hacim:** yanlılık +0,69 / +0,19 cm³; ortalama mutlak fark 0,88 / 0,68 cm³, medyan 0,23 / 0,24 cm³; ICC 0,60 / 0,74.
- **OW:** ortalama mutlak fark 1,4 mm (%3,4); ICC 0,50 / 0,54.
- **Duvar kalınlıkları:** otomatik sistematik olarak +0,15–0,21 mm kalın; göreli fark %9–16.
- **IOD_mf / IOD_d:** ortalama mutlak fark 2,0 / 1,7 mm; ICC 0,31 / 0,41.
- **Genel örüntü:** medyan farklar küçük; ICC'leri birkaç büyük hata düşürüyor (geniş BA sınırları).

**Nokta doğruluğu (175 denek; çerçeve uyuşmayan 4 denek listelendi: 123, 162, 335, 357):**
- Bütün noktalar: ortalama 1,32 mm, medyan 0,41 mm, %90'lık 3,49 mm.
- ≤2 mm oranı %74,1; ≤4 mm oranı %92,2.
- En zayıf noktalar d ve mf: medyan 1,9–2,5 mm, ≤2 mm oranı %35–54.

**Cinsiyet (0CJ modelleri otomatik girdiyle; sadakat: araştırmacı girdisiyle tüm test AUC 0,845 / 0,822 / 0,922, 0CJ ile birebir):**

| Set | Girdi (n=179) | Doğruluk | Erkekte | Kadında | AUC (%95 GA) | Kesin karar oranı / doğruluğu |
|---|---|---|---|---|---|---|
| A-LDA | araştırmacı | %76,5 | %65,9 | %85,6 | 0,834 (0,772–0,890) | %31,3 / %85,7 |
| A-LDA | otomatik | %74,3 | %82,9 | %67,0 | 0,852 (0,791–0,906) | %30,2 / %96,3 |
| B-RF | araştırmacı | %74,3 | %67,1 | %80,4 | 0,808 (0,740–0,868) | %3,4 / %83,3 |
| B-RF | otomatik | %53,6 | %9,8 | %90,7 | 0,559 (0,475–0,645) | %0,6 / – |
| C-SVM | araştırmacı | %83,2 | %74,4 | %90,7 | 0,912 (0,866–0,953) | %36,9 / %95,5 |
| C-SVM | otomatik | %78,2 | %67,1 | %87,6 | 0,827 (0,768–0,886) | %22,3 / %90,0 |

- Otomatik sonucu olmayan 15 denek "karar yok" sayılınca (n=194) doğruluk: A %68,6, B %49,5, C %72,2.
- **Okuma:**
  - Ölçü modeli (A) otomatik girdiyle aynı ayırma gücünü koruyor (AUC 0,852 / 0,834). Ancak karar eşiği erkek yönüne kayıyor.
  - Biçim modeli (B) otomatik noktalarla çöküyor: AUC 0,559, erkeklerin %90'ı kadın deniyor. Otomatik d ve mf noktalarının yanlılığı biçimi kaydırıyor.
  - C'de düşüş bu yüzden.
