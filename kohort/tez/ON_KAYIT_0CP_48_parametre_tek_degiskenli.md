# Ön kayıt 0CP: 48 parametrenin her biri için tek değişkenli cinsiyet tahmini

Tarih: 2026-12-23, hesaplamadan önce. 0CK §3'ün (H₂ tek değişkenli) aynı yöntemle genişletilmesidir.

## 1. Neden
0CK'da tek değişkenli analiz 27 değişkende yapıldı (AI ve PC hariç, ortalamalar ve kırpılmamış hacim yok).
Araştırmacı ham veri tablosundaki 48 parametrenin her biri için cinsiyet tahmini istedi.

## 2. Değişkenler (48)
- 12 ölçüm × sağ / sol / sağ-sol ortalaması = 36: OW, OH, derinlik, hacimK, hacim (kırpılmamış), OI, APalan, APcevre, kal_sup, kal_inf, kal_med, kal_lat.
- Tek ölçüler 5: IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid.
- İşaretli asimetri indeksleri 7: AI_OW, AI_OH, AI_derinlik, AI_hacim, AI_OI, AI_APalan, AI_APcevre.

## 3. Örneklem
n = 393 (E 196, K 197), 0CK ile aynı. Eksik değeri olan birey o değişkenden çıkarılır; n tabloda yazılır. Hiçbir birey değerine bakılarak dışlanmaz.

## 4. Yöntem (her değişken ayrı ayrı; 0CK §3 ile aynı)
- Tek değişkenli doğrusal diskriminant fonksiyonu: D = a·x + b (standartlaştırılmış merkezler ±), grup merkezleri, kesim noktası = merkezlerin orta noktası; hangi yönün erkek olduğu yazılır.
- Wilks λ ve F (sd 1, n−2), p.
- Doğruluk: yeniden yerine koyma ve leave-one-out (toplam, erkek, kadın). LOO toplam doğruluk için Wilson %95 GA.
- ROC: AUC ve %95 GA (2000 bootstrap, tohum 20261223), Youden kesim noktası, duyarlılık ve özgüllük (erkek pozitif).
- Posterior olasılık ≥0,95 ile karar verilen birey oranı ve bunlardaki doğruluk.

## 5. Okuma kuralı
- Betimleyicidir; değişkenler arası çoklu karşılaştırma düzeltmesi yapılmaz (cinsiyet farkının sınaması 0CK H₁'de BH ile yapıldı ve değişmez).
- 0CK'da hesaplanmış 27 değişkenin sonuçları yeniden üretilmelidir (LOO ve AUC birebir); tutmazsa önce fark araştırılır.
- Asimetri indeksleri ve ortalamalar 0CK'nın ön kayıt dışı uzantısı olarak işaretlenir.

## 6. Çıktı
`tez_tek_degiskenli_48.csv`; Bulgular'da Ek tablo (48 satır) ve tek paragraf.
