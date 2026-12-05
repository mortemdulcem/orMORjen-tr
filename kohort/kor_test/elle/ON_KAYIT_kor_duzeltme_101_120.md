# On kayit — kor test duzeltmeleri, denek101-120 (2026-12-05, sonuclar gorulmeden yazildi)

Girdi: arastirmacinin, tam otomatik teslim ettigim Slicer dosyalarini duzelttigi 20 paket
(`denekNNN_slicer_düzeltme.rar`, 101-120).

## Kurallar
1. Bu denekler KOR TEST'tir. Duzeltmelerden hicbir esik, atlas, sablon, yerlesim kurali ya da
   ayar TURETILMEZ; `egitim/` klasorune ve capraz dogrulama katlarina GIRMEZ.
2. Her pakette once paketteki BT, o denegin ham DICOM'u (denekNNNd_com.part1/2) ile voksel
   duzeyinde karsilastirilir. Ozdes degilse olgu karsilastirmaya ALINMAZ, sebebiyle raporlanir.
3. Arastirmaci olcumu: `elle_olc.py` (hat 6-8. adim; paketteki segmentasyon arastirmacinindir).
4. Karsilastirma tanimlayicidir, yalniz su olculer raporlanir:
   - landmark sapmasi: her nokta icin otomatik - arastirmaci Oklid uzakligi (mm);
     rim egrileri icin simetrik ortalama en yakin nokta uzakligi (mm);
   - parametre farki: OTOMATIK - ARASTIRMACI (hacim cm3, uzunluklar mm).
   Ozet: medyan, ortalama, en kotu deger, olgu adiyla. Hicbir olgu degerine bakilarak dislanmaz.
5. "Hatalarin ogrenilmesi" bu kurallar icinde YALNIZ tanimlamadir (hangi nokta, hangi yonde,
   ne kadar). Yontemi bu olgularla degistirmek ancak arastirmacinin acik karariyla ve bu olgularin
   kor testten cikarilmasiyla yapilabilir.

## Ek (2026-12-05 20:36, sonuclar gorulmeden): ayni kurallar denek121-130 paketlerine de uygulanir.

## Ek (2026-12-05 20:45, sonuclar gorulmeden): ayni kurallar denek131-150 paketlerine de uygulanir.
