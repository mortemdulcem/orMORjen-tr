# 0CE — ÖN KAYIT: otomatik landmarklara araştırmacı düzeltmelerinden öğrenilmiş sistematik kayma düzeltmesi

Tarih: 2026-12-06 (TRT) · **Bu belge koşudan ÖNCE yazıldı.** Eğitim kümesinde
otomatik ile araştırmacı landmarkları arasındaki kaymanın hiçbir özeti (yön, büyüklük) hesaplanmadı.
Envanter adımında yalnız çerçeve uyumu denetlendi: denek başına 14 noktanın medyan uzaklığı.
Dayanak: araştırmacı talimatı 2026-12-06 12:27 ("ikisini de yapmak zorundasın, birinci yol tezim için") ve 12:30 ("1. işi yap").

## 0. Açıklama — bu belgeden önce bilinenler
- **Kör küme 101–150 (49 denek):** `SONUC_kor_duzeltme_101_120.txt` içinde otomatik ile araştırmacı
  arasındaki kayma yönü zaten görüldü (d ~1,6 mm, mf ~1,0 mm önde; apeks önde/aşağıda/yanda).
  Bu yüzden 101–150 bu hipotez için **saf değildir**. Bu kümedeki sınama İKİNCİL sayılır.
- **Asıl doğrulama:** Araştırmacının henüz göndermediği kör düzeltmelerde yapılır (151 ve sonrası).
  O kümede kayma hiç görülmedi.
- **Hat zaten kısmen öğreniyor:** F atlası (`0BW`) denek1–20 ve 201–220'nin düzeltmelerinden kuruldu
  (15, 204, 211 hariç). ek/fmo yerleşimi `0BR`'de düzeltmelerden öğrenildi.
  Bu çalışma, atlasın düzeltemediği **artık sistematik kaymayı** hedefler.

## 1. Veri
- **Otomatik:** güncel hattın (Y kuralı, `0BY`) eğitim deneklerindeki çıktısı (`out/kohortY/<d>.json` → `mrk`).
  Özgün BT çerçevesine geri çevirme, `tam_olcum_paket.sh` içindeki dönüşümün birebiridir (`an/lmduz_veri.py`).
- **Araştırmacı:** `egitim/<d>`, yani düzeltilmiş landmark ve rim eğrileri (`params.load_scene`).
- **Öğrenme kümesi:** 1–100 ve 201–300 içinde her iki tarafı da tam olan denekler, aşağıdakiler hariç.
  - **F atlası denekleri (37):** Otomatik çıktıları kendilerini içeren atlasla üretildi; artıkları küçük görünür.
  - **Kimlik kaydı sorunlu denekler (kayıtlı, sonuçtan bağımsız):** denek24 (= hasta10), denek50 (= hasta11),
    denek245 (= hasta7), denek255 (= hasta5), denek251 (= denek249 mükerrer).
    Kaynak: `0BN`, `duzeltme_isle.AYNI_KISI`.
- **Değere bakılarak hiçbir denek dışlanmaz.** Medyan kullanıldığı için uç değerler ayrıca ayıklanmaz.

## 2. Yöntem (tek ayar)
Her taraf `s` için çerçeve **otomatik** çıktıdan kurulur, çünkü uygulamada araştırmacı noktası yoktur:
`c, n, u, v = landmark._duzlem_cerceve(E_oto[s], apex_oto[s])`.

Nokta türü `b` için kayma bileşenleri şöyle tanımlanır, sol taraf aynalanır (`sgn` = +1 sağ, −1 sol):
`δ = [(p_elle − p_oto)·n, (p_elle − p_oto)·u, sgn·(p_elle − p_oto)·v]`

**Öğrenilen düzeltme:** her nokta türü için, öğrenme deneklerinin iki tarafı birlikte alınarak
**bileşen bazında medyan** δ̂_b (3 sayı; 7 nokta türü için toplam 21 sayı).

**Uygulama:** `p_yeni = p_oto + δ̂_n·n + δ̂_u·u + sgn·δ̂_v·v`.

Ölçek, poz ya da cinsiyet terimi yoktur. Başka ayar denenmez.

## 3. Birincil sonuç ve kabul ölçütü (nokta türü başına ayrı)
- **Hata:** denek düzeyinde, iki tarafın ortalaması alınır: `e = ort_s ‖p − p_elle‖`.
- **Taban:** `e_oto`. **Yeni:** `e_yeni`.
- **Eğitimde 5 katlı çapraz doğrulama.** Kat, `0BQ` §3'tekiyle aynıdır: SHA-256(kişi) mod 5.
  Her denek yalnız kendi katı dışındaki deneklerden öğrenilen δ̂ ile düzeltilir.
- **Kabul (`tez-kabul-sinamasi`; üç koşulun hepsi, nokta türü başına):**
  1. Eşleştirilmiş Wilcoxon p < 0,05 **ve** ortalama(e_oto − e_yeni) > 0. p değerlerine
     7 nokta türü üzerinden **Holm** düzeltmesi uygulanır.
  2. Denek düzeyinde bootstrap (20.000) ile ortalama iyileşmenin %95 GA alt sınırı > 0.
  3. Tek-denek çıkarma sınamasında deneklerin en az n−1'inde koşul 1 korunur.
- Üç koşulu sağlayan nokta türü **aday** olur.
- Aday, kör kümede (§4) kötüleşmiyorsa hatta eklenir. Sağlamayan nokta türü **değişmez**.

## 4. Kör küme
- Son δ̂ bütün öğrenme kümesinden öğrenilir ve dondurulur (SHA-256 kaydı).
- **İkincil (saf değil):** kör 101–150'de aynı üç koşul uygulanır, rapor edilir.
- **Asıl:** araştırmacının sonraki kör düzeltmelerinde (151 ve sonrası), δ̂ değiştirilmeden.
- **Ret kuralı:** Aday bir nokta türü kör kümede **anlamlı kötüleşirse** (Wilcoxon p < 0,05,
  ortalama < 0) hatta eklenmez.

## 5. İkincil sonuçlar (yalnız aday nokta türü varsa)
Parametre hatası (OTO − ELLE): derinlik, IOD_d, IOD_mf ve hacim. Hesap, düzeltilmiş landmarklarla
elle ölçüm yolunda (`elle_olc` mantığı, otomatik egri) yapılır. Bu sonuçlar betimseldir, kabul ölçütü değildir.

## 6. Tez kuralı
Tez verisi araştırmacının kendi ölçümleridir (`0CC`). Bu düzeltme yalnız **otomatik yöntemi** iyileştirir.
Otomatik yöntem tezde doğrulama bölümünde anlatılır. Tez metnine yazılacak her cümle kaynaklı olmalıdır.
