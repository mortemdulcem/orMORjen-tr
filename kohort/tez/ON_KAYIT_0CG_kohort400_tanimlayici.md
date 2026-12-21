# 0CG — ÖN KAYIT: 400 deneklik tez kohortu ve kör tanımlayıcı istatistik

**Yazıldığı tarih: 2026-12-21 (İstanbul), sonuçlara bakılmadan önce.**
Araştırmacı talimatı (2026-12-21 10:55): *"artık 400 vaka üzerinden istatistik ve kohort çıkarma sırası geldi hepsini ben ölçtüm ... türklere özgü yapacağız"*; 10:56: *"hayır cinsiyet alma şu an"*.

`0CC` gereği **tez verisi araştırmacının ölçümüdür** (düzeltme paketlerinden `elle_olc.py` ile hesaplanan değerler). Otomatik ölçüm bu tabloya girmez.

## 1. Kaynak
- denek1–100 ve 201–300: `kohort/elle_duzeltme/denekN_ELLE_OLCUM.json`
- denek101–200 ve 301–400: `kohort/kor_test/elle/denekN_ELLE_OLCUM.json`
- Her denekte tek ölçüm dosyası vardır (400/400, çift yok — denetlendi).
- `*_kendi_landmark_*` adlı önceki ölçümler (315, 317, 335) tabloya girmez; tabloya düzeltme paketinin ölçümü girer.

## 2. Mükerrer kuralı (değere değil KİMLİĞE dayalı; `0K` §4.5, `0Q`)
- Aynı BT (voksel düzeyinde birebir aynı görüntü) iki denek numarasına yüklenmişse **aynı kişidir**; kohortta **bir kez** yer alır.
- Hangisinin kalacağı değere bakılmadan, önceden sabit kuralla belirlenir: **küçük numaralı denek kalır**, büyük numaralı mükerrer olarak işaretlenir ve istatistiğe girmez.
- Mükerrer denetimi: kesit sayısı + voksel boyutu aynı olan bütün denek grupları için görüntünün tam SHA-256 özeti (int64) karşılaştırılır. Bilinen kayıtlar: 312=313, 392=394, 200=5, 184=50, 272=273 (son ikisi 1–300 kayıtlı özetle ve notlarla).
- Pilot olgularla (hasta5–18) aynılık kohorttan çıkarmaz (pilotlar tez verisi değildir, `0BN`).

## 3. Dışlama
- **Hiçbir denek ölçülen DEĞERİNE bakılarak dışlanmaz** (`0K` §4.1).
- Kalite kapısı işaretli denekler (elle ölçümde `RED` ya da `hacim_veri_setine_yazilabilir=False`) birincil çözümlemede **kalır**, işaretleriyle birlikte.
- **Önceden ilan edilmiş duyarlılık çözümlemesi:** aynı tanımlayıcı istatistik, bu işaretli denekler çıkarılarak tekrarlanır; iki sonuç da bildirilir.

## 4. Değişkenler (tez Tablo 3.2 — olgu başına ölçülen blok)
OW, OH, derinlik, hacim (**birincil `hacimK`** — kubbe kırpılmış; `hacim` ham değer ayrıca tabloda), OI, kenar kalınlıkları (sup/inf/med/lat, bölgesel medyan), IOD_mf, IOD_d, BOW_ek, BOW_fmo, APalan, APcevre, asimetri indeksleri (işaretli: (sağ−sol)/ortalama×100), centroid büyüklüğü.
Çift taraflı değişkenlerde ayrıca olgu başına sağ/sol ortalaması (`0K` §5) yazılır.

## 5. Kör tanımlayıcı istatistik (cinsiyet KULLANILMAZ)
Her değişken için: n, ortalama, SS, ortanca, ÇAA (Q1–Q3), en küçük–en büyük, Shapiro–Wilk p.
Sağ–sol karşılaştırması (eşleştirilmiş): fark dağılımı normalse eşleştirilmiş t, değilse Wilcoxon işaretli sıra; etki büyüklüğü ve ortalama farkın %95 GA'sı. Çoklu karşılaştırma: taraf sınamaları için Bonferroni (sınama sayısına bölünmüş α) ve Benjamini–Hochberg FDR q=0,05 ayrı sunulur.
**Ara bakış yoktur;** tablo kilitlendikten sonra bir kez koşulur.

## 6. Kilit
`kohort/tez/kohort400.csv` yazılınca SHA-256 özeti bu belgeye ve `0AS` kilit zincirine eklenir. Cinsiyet dosyası/kuralı bu kilit alınana kadar okunmaz; cinsiyete göre çözümleme ayrı bir adımdır ve araştırmacı istediğinde yapılır.

## 7. KİLİT (istatistik koşulmadan önce yazıldı)
| | |
|---|---|
| Tarih | 2026-12-21 11:08 İstanbul |
| `kohort400.csv` SHA-256 | `35779317e04278dfdf40ce5bc1d3b35fd476a68a516262c79c5e587a9d58c719` |
| Satır | 400 denek; analize giren **393** |
| Mükerrer (çıkarılan → kalan) | 200→5 · 184→50 · 119→118 · 186→168 · 273→272 · 313→312 · 394→392 |
| Mükerrer kanıtı | `bt_ozet_dicom_int64.json` (167 denek, ham DICOM'dan tam hacim SHA-256) + 1–300'de kayıtlı `voksel_sha`. 118=119 ve 168=186 bu denetimde ilk kez bulundu. |
| İşaretli (duyarlılıkta çıkar) | 10 denek: 29, 36, 81, 208, 231, 248, 316, 340, 342, 345 |
| Eksik değer | yok (analize giren 393 satırda bütün sütunlar dolu) |
| Cinsiyet okundu mu | **hayır** |

## 8. KİLİT DEĞİŞİKLİĞİ — asimetri indeksleri işaretliye çevrildi (2026-12-21 11:09)
- **Ne bulundu:** ilk tanımlayıcı koşuda `AI_*` sütunlarının en küçük değeri 0 çıktı; `elle_olc.py` asimetri indeksini **mutlak** yazıyor. Onaylı protokol (2026-10-26, `01`) ve bu ön kaydın §4'ü **işaretli** tanımı öngörür.
- **Ne yapıldı:** `AI_*` = (sağ − sol)/ortalama × 100, kohort tablosundaki sağ/sol değerlerden yeniden hesaplandı (`AI_hacim` `hacimK` üzerinden). Denetim: her hücrede |işaretli| = kayıtlı değer (±0,01) — **400/400 tuttu**. Başka hiçbir sütun değişmedi.
- **Yeni SHA-256:** `97d44dcec1f738ab4d19169801bc4f417108d511b03575a2646f1af3dc60e2af` (önceki: `35779317…c719`).
- Bu bir tanım düzeltmesidir, sonuca bakılarak yapılmış bir seçim değildir; yine de kayda geçirilir. Kaynak kod (`elle_olc.py`) ayrıca düzeltilmelidir — açık iş.

## 9. EK ÖN KAYIT — parametre 25–43 (2026-12-21 11:57, hesaplamadan önce)
Araştırmacı (11:55): *"43 parametreyi tamamla işte hepsinin bazıları kohorta bağlıydı"*.
- **26–37 landmark koordinatları:** 12 nokta (d, mf, fmo, ek, mso, o; sağ/sol), araştırmacının ölçümünü üreten paketten. Doğrulama: noktalardan yeniden hesaplanan OW sağ/sol, OH sağ/sol, IOD_mf ve BOW_ek, ölçüm dosyasındaki değeri 0,02 mm içinde tutmalı — **393/393 tuttu** (`landmark12_393.json`; 24, 68, 100, 208'de depo kopyasındaki boş dosyalar yerine özgün paketlerden alındı). Koordinatlar Slicer landmark dosyalarının kendi çerçevesindedir (dosyada `coordinateSystem: LPS`; ön kayıtta önce RAS yazılmıştı, dosyadan okunarak düzeltildi); araştırmacının landmark kümesinde porion yoktur, bu yüzden Frankfort çerçevesine çevrilmez. Procrustes döndürme ve ötelemeyi giderdiği için 39–43 bundan etkilenmez.
- **38 centroid büyüklüğü:** 12 noktanın ağırlık merkezine uzaklıklarının kareleri toplamının karekökü; ölçüm dosyasındaki değerle karşılaştırılır.
- **39 Procrustes çakıştırması:** genelleştirilmiş Procrustes analizi (ölçek centroid=1, öteleme, döndürme), `an/landmark.gpa` (SlicerMorph GPA ile birebir doğrulanmış uygulama).
- **40–42 PC1–PC3:** Procrustes koordinatlarının kovaryans matrisinde temel bileşen analizi; olgu başına skor ve açıklanan varyans yüzdesi.
- **43 ince plaka spline:** PC1 boyunca ortalama biçimden ±3 SS uçlara deformasyon, ön (koronal) izdüşümde ızgarayla; nitel görsel.
- **25 yönlü asimetri değerlendirmesi:** her asimetri indeksi için işaretli değerin sıfırdan farkı tek örneklem sınamasıyla (normalse t, değilse Wilcoxon), 7 sınama için Bonferroni (α=0,05/7). Anlamlıysa `yönlü asimetri` (yönü ortalamanın işaretiyle), değilse `yönlü asimetri yok`; ayrıca sağın büyük olduğu bireylerin yüzdesi. Tekrarlı işaretleme olmadığından Procrustes ANOVA'nın ölçüm hatası terimi bu veride kurulamaz; biçimde yön asimetrisi, yansıtılmış ve etiketi değiştirilmiş konfigürasyonla eşleştirilmiş permütasyon sınamasıyla (10 000) değerlendirilir.

## 10. §9 SONUÇ KAYDI ve sapmalar
- Landmark doğrulaması 8 mesafeye genişletildi (IOD_d ve BOW_fmo eklendi): ilk koşuda denek78 ve denek89'da düzeltme paketinin depo kopyasında boş dosya olduğu için otomatik paket seçilmişti; centroid karşılaştırması bunu yakaladı (0,66 fark). Özgün paketlerden alındı; **393/393 sekiz mesafede de tuttu**, centroid kayıtlı değerle en çok 0,005 farklı (yuvarlama).
- Depodaki 5 boş landmark dosyası (24, 68, 78, 89, 100) özgün paketlerden onarıldı. Kalan 5 boş dosya apertür eğrisi (`rim`) dosyasıdır ve bu analizi etkilemez.
- **Sapma:** GPA için `an/landmark.gpa` yerine standart tam GPA (centroid=1, yansımasız döndürme) aynı betikte yazıldı; çünkü `an/landmark.gpa` şablon ortalaması içindir ve ölçeği 1'e çekmez. Doğrulama: girdiler rastgele döndürülüp ötelendiğinde sonuç 1,9×10⁻¹⁵ içinde aynı.
- Çıktılar: `kohort393_43parametre.csv` (birincil tablo + 36 koordinat + PC1–3), `p39_procrustes_koordinat.csv`, `gm_25_43_ozet.json`, `p43_ince_plaka_spline.png`.
