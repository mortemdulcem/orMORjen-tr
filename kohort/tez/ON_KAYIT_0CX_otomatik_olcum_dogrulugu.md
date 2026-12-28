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
