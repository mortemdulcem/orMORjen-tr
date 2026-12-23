# 0CR — SONUÇ (ön kayıt ON_KAYIT_0CR, commit 4ab3fb9; SHA b157c0150989d433)
Tüm değerler tez_0CR_A*.csv dosyalarındadır. Sapma: A6 iç içe seçimde ilk koşuda sağ+sol seçildikten sonra ortalama sütunu tam doğrusal olduğu hâlde seçilebiliyordu (hesap hatası). Koşul sayısı >1e4 olan adaylar dışlanarak yeniden koşuldu; sabit LDA6 sonucu 80,86→80,50 (yeni rastgele bölmeler), iç içe 79,35→79,33. Eşik/ölçüt değişmedi.
- A1: LDA 0,95 eşikte %24,94 sınıflanan / %96,94 doğru; %95 doğruluk için eşik LDA 0,90 (%41,2 sınıflanan), LR 0,92 (%32,3). Aralık doğrulukları LDA 63,9 / 76,9 / 87,4 / 96,9.
- A2: Brier LDA 0,136 (kesişim 0,029, eğim 0,899); LR 0,136 (−0,002; 0,924); LR bootstrap iyimserlik düzeltmeli EAA 0,891 (görünür 0,899).
- A3: Cllr 0,608 (iki model); yanıltıcı E %20,4, K %17,8; güçlü yanıltıcı %1,5. Tek değişkenli TOO 1,24–14,58.
- A4: hata %1/2,5/5/10 → doğruluk 81,3/79,5/75,3/67,4 (hatasız 81,9 öğrenme).
- A5: sol 81,2; sağ 79,4; hacimsiz 79,4; apertür 72,8; mesafe 72,5; kalınlık 61,8.
- A6: sabit LDA6 test %80,5 (73,7–86,4); iç içe %79,3 (72,0–86,4).
- A7: yaş LR testi χ²=9,07 p=0,003; etkileşim χ²=6,88 sd=7 p=0,441; LOO değişmedi (81,4).
- A8: logCS 71,5; biçim 80,4; allometri düzeltilmiş 80,2; form 83,2 (EAA 0,900); cinsiyet×logCS p=0,619.
- A9: medial–lateral/dikey CR=0,898 p=0,017 (E 0,917 p=0,026; K 0,795 p=0,007); üst–alt CR=1,008 p=0,175.
- A10: önsel 0,3/0,7 → doğruluk 78,1/78,4, sınıflama önsel yönüne kayar.
- A11: etiketsiz Gauss karışımı cinsiyetle %80,9 uyum.
Yapılamayan (veri yok): gözlemci içi/arası TEM-ICC, supraorbital/optik kanal/SOF/açılar, MorphoPASSE.
