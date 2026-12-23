# ÖN KAYIT 0CN — Yaş grubu × cinsiyet, ayrıntılı landmark/biçim analizi ve popülasyon karşılaştırması

**Tarih:** 2026-12-23 · Araştırmacı talebi (aynı gün): yaş aralıklarında cinsiyet farkı; koordinat, landmark ve geometrinin ayrıntılı analizi; Avrupa, Latin Amerika ve diğer popülasyonlarla parametre bazında karşılaştırma. Onaylanan plan: Claude Doc eb47823f. Sonuçlar görülmeden yazıldı. Makine öğrenmesi yok (0CC). Ana analizler (0CK, 0CM) değişmez.

## 1. Veri
0CG kilitli tablosu, 393 birey (`kohort393_43parametre.csv`), landmarklar `landmark12_393.json`. Cinsiyet ve yaş DICOM başlığından (`etiket/denek_cinsiyet_yas_dicom.csv`). Kalite işaretli bireyler çıkarılmaz.

**Yaş grupları (araştırmacının 18–25 / 25–45 / 45–65 önerisinin çakışmasız biçimi):** 18–24, 25–44, 45–65. Sonuç görülmeden sayılan dağılım: 18–24 E 31 / K 28; 25–44 E 74 / K 75; 45–65 E 91 / K 94. Sınırlar sonuçtan sonra değiştirilmez.

**Değişkenler (A ve B §1):** OW, OH, derinlik, hacimK, OI, APalan, APcevre, kal_sup, kal_inf, kal_med, kal_lat (sağ ve sol), IOD_mf, IOD_d, BOW_ek, BOW_fmo, centroid.

## 2. A — Yaş grubu × cinsiyet
1. Her yaş grubu × cinsiyet hücresinde n, ort ± SS, ortanca (Ç1–Ç3).
2. Her yaş grubunda cinsiyet farkı: 0CK §2 kuralı (iki grupta Shapiro p≥0,05 → t; Levene p<0,05 → Welch; değilse Mann–Whitney U); Cohen d ve %95 GA; BH her yaş grubunun kendi değişken ailesinde.
3. İki yönlü ANOVA (tip II): değişken ~ cinsiyet + yaş grubu + cinsiyet × yaş grubu; her terim için F, p; etkileşim p'lerine değişkenler arasında BH. Etkileşim q<0,05 ise "cinsiyet farkı yaşa göre değişiyor" denir.
4. Ana 6 değişkenli diskriminant fonksiyonunun (0CK) LOO sınıflamaları yaş gruplarına ayrılır; grup başına doğruluk (E/K/toplam) ve gruplar arası fark için ki-kare (beklenen hücre <5 ise Fisher–Freeman–Halton). Fonksiyon gruplarda yeniden kurulmaz.

## 3. B — Landmark ve biçim (12 nokta: d, mf, fmo, ek, mso, o; sağ/sol)
1. **Landmark başına cinsiyet farkı:** GPA koordinatlarında erkek ve kadın ortalama konumları arasındaki uzaklık; anlamlılık 10 000 permütasyon (tohum 20261224); 12 p'ye BH. Ayrıca 0CM ile tutarlılık için mso olmadan aynı tablo yorumlanmaz, yalnız 12 noktalı sonuç raporlanır.
2. **Landmarklar arası mesafe matrisi (EDMA):** her bireyde 66 öklid mesafesi (mm). Her mesafede cinsiyet farkı 0CK §2 kuralıyla, Cohen d; 66 p'ye BH. Büyüklükten arındırılmış biçim: mesafe / centroid büyüklüğü oranlarında aynı sınama. Sunum: 12×12 Cohen d ısı haritası (alt üçgen ham, üst üçgen oran).
3. **Sağ–sol biçim asimetrisi:** sol konfigürasyon (6 nokta) aynalanıp sağla eşlenir; yönlü asimetri: eşleştirilmiş farkların ortalama vektörünün büyüklüğü, işaret çevirme permütasyonuyla p (10 000). Bireysel asimetri büyüklüğü (Procrustes uzaklığı) kadın ve erkekte Mann–Whitney ile karşılaştırılır.
4. **Ortalama biçim vektörleri:** erkek ortalamasından kadın ortalamasına landmark vektörleri, üç ortogonal görünümde, sabit büyütmeyle (×5; büyütme şekil altyazısında yazılır).
5. **PCA yük tablosu:** PC1–PC5 varyans yüzdeleri; her PC'de en çok yük taşıyan üç nokta; PC skorlarında cinsiyet farkı (0CK §2 kuralı, BH).
6. **Matrisler:** 0CK değişkenlerinin Pearson korelasyon matrisi erkek ve kadında ayrı ısı haritası. Kovaryans matrislerinin eşitliği için Box M (0CK'de raporlandı; burada yinelenir, yeni sınama değildir).

## 4. C — Popülasyon karşılaştırması
**Kaynak seçme kuralı (sonuç görülmeden):** PubMed ve Consensus'ta yetişkin, BT ya da KIBT ile ölçülmüş, cinsiyete göre ayrı ortalama, SS ve n bildiren orbita çalışmaları. Kuru kafatası ve kumpas çalışmaları dışarıda. Bölge, örneklemin ülkesine göre atanır: Avrupa; Sahra altı Afrika; Doğu Asya; Güney Asya; Orta Doğu ve Kuzey Afrika; Latin Amerika; Türkiye (iç karşılaştırma). Irk/tarihsel tipoloji adları kullanılmaz. Her bölgede bulunan uygun kaynakların tamamı alınır; ayıklama sonuçlara bakılarak yapılmaz.
**Tanım uyumu:** her kaynak ölçümü bu çalışmanın tanımıyla karşılaştırılır (OW uç noktaları, OH dikliği, hacmin ön sınırı, IOD noktası). Uyumlu / kısmen uyumlu / uyumsuz olarak işaretlenir; uyumsuzlar tabloda kalır, testten çıkarılır.
**Sınama:** cinsiyet ayrı, özet istatistiklerden Welch iki örneklem t; Türk değeri kaynağın bildirdiği tarafla eşleşir (taraf belirtilmemişse sağ–sol ortalaması). Ortalama farkı, %95 GA, p; tüm karşılaştırmalara BH; standardize fark (Hedges g).
**BT verisine uygulama:** tanımı uyumlu her yeni kaynak için kesim noktası = kadın ve erkek ortalamalarının orta noktası; bu çalışmanın 393 bireyinde E/K/toplam doğruluk (0CI ve §4.11 yöntemi).
**Yerleştirme:** BT verisine uygulanan ölçütler ve A ile B Bulgular'a; yayımlanmış ortalamalarla karşılaştırma ve yorum Tartışma'ya.

## 5. Değiştirilmezlik
Sonuç görüldükten sonra yaş sınırları, değişken listesi, sınama kuralları, BH aileleri, tohumlar ve kaynak seçme kuralı değiştirilmez. Değişiklik gerekirse ayrı bölümde gerekçesiyle yazılır.
