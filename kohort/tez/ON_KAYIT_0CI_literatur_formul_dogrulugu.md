# ÖN KAYIT 0CI — Literatür formüllerinin bilinen cinsiyette doğruluğu ve bilinmeyenlere uygulanması

**Tarih:** 2026-12-21 · **Araştırmacı:** "ulan sende yok mu var ya excel dosyaları zaten" (cinsiyet bilgisinin elde olduğunu bildirdi). 0CH §7'de öngörülen ayrı ön kayıttır; sonuç görülmeden yazıldı.

## 1. Cinsiyet kaynağı
`etiket/denek_cinsiyet_kurali.csv` (araştırmacı bildirimi, 2026-11-11): denek1–100 = erkek, denek201–300 = kadın. denek101–200 ve denek301–400 için kural yok → **bilinmeyen**.
Analiz kümesi 0CG kilitli tablosundaki 393 birey; mükerrerler zaten çıkarılmış.

## 2. Bilinen kümede doğruluk
0CH'deki yedi formülün her biri (P(E) ≥ 0,5 → erkek) bilinen bireylere uygulanır. Her formül için: toplam doğruluk, erkekte doğruluk, kadında doğruluk, n. Ayrıca 0CH §5'in 0,95 eşiğiyle karar verilen oran ve o kararların doğruluğu. Seçim ya da eşik ayarı yapılmaz; yedi formülün hepsi raporlanır.

## 3. Bilinmeyenlere uygulama
Bilinmeyen bireylerin her biri için yedi formülün tahmini ve olasılığı yazılır; yanına her formülün §2'de bilinen kümede ölçülen doğruluğu konur. Hangi formüle güvenileceği araştırmacının kararıdır; bu adımda birleştirme ya da seçim yapılmaz.

## 4. Yapılmayan
Bu adımda yeni model kurulmaz (tez §3.10.2 diskriminant/lojistik analizi ayrı ön kayıtla yapılır).

## 5. Kilit
SHA-256 (§1–4): f3705476f5d5c9e70393c144e6c7f9c6c7bfbb51e9cef0301cf6ce95a7b73d51 (2026-12-21 13:18, hesaplamadan önce).

## 6. Sonuç (kilitten sonra)
Bilinen küme: 199 birey (erkek 100, kadın 99). Bilinmeyen: 194.

| Formül | Doğruluk % | Erkekte % | Kadında % |
|---|---|---|---|
| Can2022 OW sağ | 50,3 | 100 | 0 |
| Can2022 OW sol | 50,3 | 100 | 0 |
| Can2022 BOW | 58,3 | 95,0 | 21,2 |
| Can2022 IOD | 50,3 | 100 | 0 |
| Kocaman Aslantürk RW | 61,8 | 88,0 | 35,4 |
| Kocaman Aslantürk IOM | 57,3 | 56,0 | 58,6 |
| Kocaman Aslantürk RC | 66,3 | 80,0 | 52,5 |
| Çoğunluk (7 formül) | 54,8 | 97,0 | 12,1 |

Hiçbir literatür formülü bu kohortta kaynağında bildirilen doğruluğa (Can 2022: %63,5–76,5) ulaşmadı; çoğu herkese "erkek" diyor (kadınlarda %0–35). Bilinmeyen 194 bireyin tahminleri `bilinmeyen_cinsiyet_literatur_tahmini.xlsx` içinde, her formülün bilinen kümedeki doğruluğuyla birlikte.
