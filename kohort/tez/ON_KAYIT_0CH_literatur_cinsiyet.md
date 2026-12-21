# ÖN KAYIT 0CH — Literatürdeki cinsiyet formüllerinin 393 bireye uygulanması

**Tarih:** 2026-12-21 · **Araştırmacı talimatı:** "Literatürdeki formülleri toplayıp ön kaydı yazmaya başla" (önceki soru: "literatüre göre bu 400 deneğin kadın mı erkek mi olduğunu ayırt et; edemediklerin için planım ayrı").

Bu belge, sonuçlar hesaplanmadan önce yazılmış ve SHA-256 ile kilitlenmiştir. Gerçek cinsiyet bilgisi bu adımda **okunmaz ve kullanılmaz**; yalnızca yayımlanmış formüller araştırmacının ölçümlerine uygulanır. Hiçbir denek değeri yüzünden dışlanmaz.

## 1. Veri
- Analiz kümesi: `kohort400.csv` içinde `analize_girer == 1` olan 393 birey (0CG kilidi 97d44dce…).
- d–ek uzaklığı (sağ ve sol), `landmark12_393.json` içindeki araştırmacının noktalarından üç boyutlu Öklid uzaklığı olarak hesaplanır.
- Diğer ölçümler kilitli tablodan: `BOW_fmo`, `IOD_d`, `IOD_mf`, `OW_sag`, `OW_sol`, `APcevre_sag`.

## 2. Taranan Türk çalışmaları ve karar (kaynağın kendi metninden okundu)

| Çalışma | Ne yayımlamış | Karar |
|---|---|---|
| Can ve ark. 2022, MKÜ Tıp Derg 13(47):296-302 (Hatay, 100 K/100 E, BT) | Tek değişkenli diskriminant fonksiyonları: katsayı, sabit, grup merkezleri | **Aday** (aşağıda) |
| Kocaman Aslantürk, uzmanlık tezi, Bursa Uludağ Üniv. (216 K/198 E, 3D Slicer) | Lojistik regresyon katsayıları (sabit YOK), cinsiyete göre ortalama ± SS | Lojistik model **uygulanamaz** (sabit yayımlanmamış). Ortalamalardan kesim noktası **aday** (aşağıda) |
| Meral ve ark. 2022/2023, Imaging Sci J 70(4):207-213 (300/300) | DFA, %73 | Tam metin bu ortamdan erişilemedi. Araştırmacı PDF'i verirse ayrı ek ön kayıtla eklenir |
| Dursun Kalkan ve ark. 2025, Adli Tıp Derg 39(2) | QDA, %86 | QDA kovaryans matrisleri yayımlanmamış → **uygulanamaz** |
| Deveer ve ark. 2014, Folia Morphol 73(2) | Ortalamalar; fonksiyon yok | Genişlik **eğri** (curved) uzaklık; biorbital/interorbital tablosu metinle çelişiyor → **dışarıda** |
| Taşkın Şenol ve ark. 2024, Int J Morphol 42(4) | Makine öğrenmesi doğrulukları | Uygulanabilir formül yok → **dışarıda** |
| Kaya ve ark. 2014, Rom J Leg Med 22(4) | OW, OH; yazarlar ölçümleri güvenilir bulmamış | Formül yok → **dışarıda** |

Türk dışı popülasyonların formülleri kullanılmaz (araştırmacı: "türklere özgü").

## 3. Aday formüller

### A. Can 2022 — yayımlanmış tek değişkenli diskriminant fonksiyonları
D = katsayı × ölçüm + sabit; grup merkezleri K = −c, E = +c. Kesim noktası merkezlerin orta noktası, D = 0 (makale sayısal kesim yazmıyor; eşit grup ve simetrik merkezlerde standart kesimdir). D > 0 → erkek.

| Kod | Makaledeki ölçüm (tanım) | Bizim karşılığımız | Katsayı | Sabit | c |
|---|---|---|---|---|---|
| CAN_OW | Orbital genişlik: dakryon – lateral kenarda dakryondan en uzak nokta | d–ek (sağ ve sol ayrı) | 0,638 | −21,553 | 0,548 |
| CAN_BOW | Biorbital genişlik: fmo – fmo | BOW_fmo | 0,280 | −26,002 | 0,638 |
| CAN_IOD | İnterorbital genişlik: dakryon – dakryon | IOD_d | 0,608 | −7,554 | 0,309 |

Can 2022'nin iki değişkenli fonksiyonu bimalar genişliği istediği için **uygulanamaz** (bu çalışmada ölçülmedi).

Kaynakta tanım: orbital genişlik dakryon ile dakryondan en uzak lateral nokta arası; bizim ektokonşiyon tanımımız (transvers bölen hattın lateral kenarla kesişimi) bununla birebir aynı değildir. Bu fark §4'teki uyum sınamasına bırakılır.

### B. Kocaman Aslantürk — yayımlanmış ortalamalardan kesim noktası (türetilmiş)
Kesim = (K ortalaması + E ortalaması)/2; değer kesimden büyükse erkek. Kaynakta tanımlar bizimkiyle aynıdır: genişlik Mf–Ec, interorbital sağ Mf – sol Mf.

| Kod | Ölçüm | Bizim | K ort ± SS | E ort ± SS | Kesim |
|---|---|---|---|---|---|
| KA_RW | Sağ orbital genişlik (Mf–Ec) | OW_sag | 39,00 ± 1,61 | 40,95 ± 1,74 | 39,975 |
| KA_IOM | İnterorbital (Mf–Mf) | IOD_mf | 20,58 ± 1,93 | 21,25 ± 2,06 | 20,915 |
| KA_RC | Sağ apertür çevresi | APcevre_sag | 123,82 ± 4,63 | 128,93 ± 4,89 | 126,375 |

Apertür alanı (RA) **dışarıda**: kaynakta Slicer "Markups to Model" yüzeyiyle, bizde Newell yöntemiyle hesaplanıyor (tanım farklı). Lateral duvar (Ec–optik foramen) bu çalışmada ölçülmedi.

## 4. Tanım uyumu sınaması (uygulamadan önce, cinsiyet bilinmeden)
Başka bir merkezin formülü, ölçüm tanımı ya da tekniği farklıysa sistematik olarak bir cinsiyete kayar. Bu yüzden her aday ölçüm için **393 bireyin birlikte ortalaması**, kaynağın kadın ve erkek ortalamaları arasında (uçlar dahil) olmalıdır. Can 2022 için kadın ve erkek ortalamaları: OW 32,94 / 34,66; BOW 90,51 / 95,07; IOD 11,91 / 12,93.

Gerekçe: kohort planı yaklaşık eşit kadın–erkek içerdiğinden, aynı tanımla ölçülmüş bir değişkenin kohort ortalaması iki cinsiyet ortalamasının arasına düşmelidir. Dışına düşüyorsa fark ölçüm tanımından ya da tekniğinden geliyordur ve formül uygulanmaz. Uygulanmayan formüller için yine de "kaçının erkek çıkacağı" betimleyici olarak raporlanır ve uyumsuzluğun kanıtı olarak gösterilir; karar tablosuna girmez.

**Açıklama (şeffaflık):** kohortun betimleyici ortalamaları bu ön kayıttan önce hesaplanmıştı (0CG §10: OW_sag 42,13, IOD_mf 20,39, IOD_d 21,38). Kural bunları bilerek ama sınama eşiği kaynakların kendi ortalamalarından gelecek biçimde yazılmıştır; eşik sonradan değiştirilmez.

## 5. Olasılık ve "karar verilemedi"
- Can 2022 fonksiyonları için: D, grup içinde birim varyanslı olacak biçimde standartlaştırılmış diskriminant skorudur; eşit öncül olasılıkla erkek olasılığı P(E) = 1 / (1 + exp(−2·c·D)).
- Kocaman Aslantürk kesimleri için: iki normal dağılım, havuzlanmış SS = √((SS_K² + SS_E²)/2), eşit öncül; P(E) = 1 / (1 + exp(−(E_ort − K_ort)·(x − kesim)/SS²)).
- **Karar eşiği tez §3.10.2 ile aynı: 0,95.** P(E) ≥ 0,95 → erkek; P(E) ≤ 0,05 → kadın; arası → **karar verilemedi**.

## 6. Birleştirme
- Her uygulanan formül ayrı sonuç verir; formüller birbirine çarpılarak birleştirilmez (aynı bireyde aynı bölgenin ölçümleri bağımsız değildir).
- Birey düzeyinde **literatür kararı**: uygulanan formüllerden en az biri karar verdi ve karar verenlerin hepsi aynı cinsiyeti söylüyorsa o cinsiyet. Karar veren formüller çelişiyorsa → **çelişkili**. Hiçbiri karar vermediyse → **karar verilemedi**.
- "Karar verilemedi" ve "çelişkili" bireyler araştırmacının ayrı planına devredilir.
- d–ek için sağ ve sol ayrı ayrı uygulanır, ikisi aynı formülün iki uygulaması sayılır.

## 7. Çıktılar
- `literatur_cinsiyet_393.csv`: denek; her formülün ölçüm değeri, D ya da x, P(E), karar; birey düzeyinde literatür kararı.
- Özet: formül başına uyum sınaması sonucu; erkek / kadın / karar verilemedi sayıları; birey düzeyinde dağılım.
- Gerçek cinsiyetle karşılaştırma (formüllerin bu kohortta doğruluğu) **bu adımda yapılmaz**; araştırmacı cinsiyet bilgisini açmaya karar verdiğinde ayrı bir ön kayıtla yapılır.

## 8. Kaynaklar
- Can AR, Korkmaz İ, Atamtürk D, Karazincir S, Duyar İ. Üst yüz ve orbita bölgesinden alınan genişlik ölçülerinin cinsiyet tayininde kullanımı. MKÜ Tıp Dergisi. 2022;13(47):296-302. doi:10.17944/mkutfd.1022278
- Kocaman Aslantürk M. Kraniyal BT ile elde edilen görüntülerin retrospektif olarak 3D Slicer programı kullanılarak radyomorfometrik yöntemlerle orbitadan cinsiyet tayini. Uzmanlık tezi, Bursa Uludağ Üniversitesi. (Tablo 3, 5, 8)
- Meral O, Toklu BB, Meydan R, Kaya A, Karadayı B, Acar T. Sexing from the orbital measurements using computed tomography images and discriminant function analysis in Turkish population. Imaging Sci J. 2022;70(4):207-213. doi:10.1080/13682199.2023.2165237
- Kalkan ED, Baransel A, Aksamoğlu M, Akbaba M, Kalkan H. Sex determination using craniometric parameters: a computed tomography-based assessment. Adli Tıp Derg. 2025;39(2):125-135.
- Deveer M ve ark. Anthropometric measurements of the orbita and gender prediction with three-dimensional computed tomography images. Folia Morphol. 2014;73(2):149-152.
- Taşkın Şenol G, Kürtül İ, Ray A, Ray G. Machine learning algorithms for sex classification by using variables of orbital structures. Int J Morphol. 2024;42(4):970-976.
- Kaya A, Uygun S, Eraslan C, Akar GC ve ark. Sex estimation: 3D CTA-scan based on orbital measurements in Turkish population. Rom J Leg Med. 2014;22(4):257-262.

## 9. Kilit
Bu belgenin §1–8 hâlinin SHA-256'sı: 30b9773bd7ddf52504fe5fa301a2877f2b43078744cefe33ba163ccf77a03e50 (2026-12-21 13:04, hesaplamadan önce).

## 10. Sonuç (kilitten sonra, 2026-12-21; kural değiştirilmedi)
Kilitli tablo SHA 97d44dce… doğrulandı, n = 393.

| Formül | Ölçüm | Kohort ort. | Kaynak K / E | Uyum | E | K | belirsiz |
|---|---|---|---|---|---|---|---|
| CAN_OW (sağ) | d–ek | 40,07 | 32,94 / 34,66 | geçmedi | (324) | (0) | (69) |
| CAN_OW (sol) | d–ek | 39,46 | 32,94 / 34,66 | geçmedi | (295) | (0) | (98) |
| CAN_BOW | fmo–fmo | 97,19 | 90,51 / 95,07 | geçmedi | (78) | (0) | (315) |
| CAN_IOD | d–d | 21,38 | 11,91 / 12,93 | geçmedi | (263) | (0) | (130) |
| KA_RW | mf–ek sağ | 42,13 | 39,00 / 40,95 | geçmedi | (71) | (0) | (322) |
| KA_IOM | mf–mf | 20,39 | 20,58 / 21,25 | geçmedi | (0) | (0) | (393) |
| KA_RC | apertür çevresi sağ | 128,45 | 123,82 / 128,93 | **geçti** | 7 | 0 | 386 |

Parantez içindeki sayılar uygulanmayan formüllerin betimleyici çıktısıdır (§4); karar tablosuna girmez. Uyumsuz formüllerin hepsi bireyleri tek yöne (erkeğe) itiyor; bu, ölçüm tanımı/teknik farkının beklenen izidir.

**Birey düzeyinde literatür kararı:** erkek 7, kadın 0, çelişkili 0, **karar verilemedi 386**. Bu 386 birey araştırmacının ayrı planına devredilir.

Dosyalar: `literatur_cinsiyet_393.csv`, `literatur_cinsiyet_ozet.csv`.

## 11. Sapma — araştırmacı talimatıyla (2026-12-21 13:07)
Talimat: "tahmini niye açmadın bütün hasta bt parametrelerini sıralayıp literatüre göre bu kadın bu erkek diye yaz". Bu nedenle §4'teki tanım uyumu sınaması ve §5'teki 0,95 eşiği **bu ek çıktı için** uygulanmadı: yedi formülün hepsi her bireye uygulandı, P(E) ≥ 0,5 erkek, < 0,5 kadın yazıldı, kesinlik (≥%95 / <%95) ayrı sütunda. Çoğunluk tahmini: 7 formülden en az 4'ü erkek diyorsa erkek.
Sonuç: çoğunluk erkek 361, kadın 32. Formül başına erkek/kadın: Can OW sağ 393/0, sol 391/2, BOW 339/54, IOD 393/0; KA RW 316/77, IOM 150/243, RC 252/141.
§10'daki ön kayıtlı sonuç değişmez; bu tablo ondan ayrı tutulur. Dosya: `literatur_cinsiyet_tahmini_393_tum_parametreler.csv`.
