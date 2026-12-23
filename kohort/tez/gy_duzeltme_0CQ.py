import json, sys
exec(open('/home/claude/gy_0CL.py', encoding='utf-8').read().split('# 9 — yinelenmis kayit')[0])
VER = json.load(open('/home/claude/surumler.json'))

# 3.4 giris: MorphoJ yerine gercek yol
repl('geometrik morfometrik analizler ise platformla bütünleşik biçimde çalıştırılan MorphoJ yazılımıyla yürütülmüştür (133).',
     'landmark koordinatları ve ölçüm değerleri bu platformdan tablo dosyaları olarak dışa aktarılmış; geometrik morfometrik ve istatistiksel analizler Python ortamında yürütülmüştür (bkz. 3.10.5).')

# 3.7.4: MorphoJ paragraflari
set_text('Geometrik morfometrik hesaplamalar MorphoJ yazılımıyla yürütülmüştür.',
 'Genelleştirilmiş Procrustes analizi, konfigürasyonların ortalama biçime yinelemeli olarak çakıştırılmasıyla uygulanmıştır (147,148). '
 'Cinsiyetin açıkladığı biçim varyansı ve Goodall F istatistiği Procrustes uzaklıkları üzerinden hesaplanmış (149), ince plaka spline deformasyon ızgaraları Bookstein’ın tanımladığı enterpolasyon fonksiyonuyla üretilmiştir (150). '
 'Landmarklar arası mesafelere dayalı karşılaştırmada, koordinat sisteminden bağımsız bir yöntem olan Öklid uzaklık matrisi analizi (EDMA) kullanılmıştır (151). '
 'Sağ–sol biçim asimetrisinin incelenmesinde sol taraftaki altı noktalık konfigürasyon aynalanarak sağ taraftaki konfigürasyonla çakıştırılmıştır. Yönlü asimetri, bireylerin eşleştirilmiş sağ–sol farklarının ortalama vektörünün büyüklüğü; bireysel asimetri ise her bireyde iki taraf arasındaki Procrustes uzaklığı olarak tanımlanmıştır. Bu ayrım, geometrik morfometride yönlü ve dalgalı asimetri için kullanılan kavramsal çerçeveye dayanmaktadır (152,153).')
set_text('3D Slicer’da işaretlenen landmarkların MorphoJ’ye aktarılmasında',
 'Landmark koordinatları 3D Slicer’ın Markups modülünden JSON dosyaları olarak dışa aktarılmış ve analiz ortamına bu dosyalardan okunmuştur. '
 'Her bireyin 12 landmarkı aynı sırayla ve sağ–sol eşleşmesi korunarak tek bir koordinat dizisinde birleştirilmiş; cinsiyet ve yaş bilgileri her bireyin kayıt koduyla eşleştirilmiştir.')
set_text('Biçim değişimlerinin görselleştirilmesinde yazılımın sınırlılığı',
 'Üç boyutlu landmark verisinden elde edilen ince plaka spline deformasyon ızgaraları niteliksel değerlendirme amacıyla kullanılmış; '
 'cinsiyet ayrımına ilişkin nicel sonuçlar Procrustes koordinatları, centroid büyüklüğü ve temel bileşen skorları üzerinden raporlanmıştır (80).')

# 3.10.1: SPSS yerine Python; Welch ve BH atiflari
repl('İstatistiksel anlamlılık düzeyi p<0,05 olarak kabul edilmiş ve analizler SPSS ⟪sürüm⟫ yazılımıyla yürütülmüştür.',
     'İstatistiksel anlamlılık düzeyi p<0,05 olarak kabul edilmiş ve analizler Python ortamında yürütülmüştür (bkz. 3.10.5).')
repl('varyanslar homojen değilse Welch düzeltmesiyle', 'varyanslar homojen değilse Welch düzeltmesiyle (154)')
repl('yanlış keşif oranını denetleyen Benjamini–Hochberg düzeltmesi', 'yanlış keşif oranını denetleyen Benjamini–Hochberg düzeltmesi (155)')

# 3.10.2: 48 parametre tek degiskenli
repl('Cinsiyet tahmini için önce her parametre ayrı ayrı değerlendirilerek tek değişkenli diskriminant fonksiyonları ve kesim noktaları hesaplanmıştır.',
     'Cinsiyet tahmini için önce 48 parametrenin her biri (12 ölçümün sağ, sol ve iki taraf ortalaması değerleri, dört interorbital ve biorbital mesafe, centroid büyüklüğü ve yedi asimetri indeksi) ayrı ayrı değerlendirilerek tek değişkenli diskriminant fonksiyonları, Wilks lambda değerleri ve kesim noktaları hesaplanmıştır.')

# 3.10.4 ve 3.10.5: yeni alt bolumler (3.10.3'un son paragrafindan sonra)
H = '3.10.3. Yayımlanmış Ölçütlerin Bu Örneklemde Sınanması'
P = 'Türk ve diğer popülasyonlarda orbita ölçümleriyle cinsiyet tahmini için'
SON = 'erkeklerde, kadınlarda ve toplamda doğru sınıflama oranları'
yeni = [
 ('h', '3.10.4. Yaş Grupları, Landmark Düzeyinde Biçim ve Asimetri Analizleri'),
 ('p', 'Cinsiyet farkının yaşla değişip değişmediği, örneklem 18–24, 25–44 ve 45–65 yaş gruplarına ayrılarak incelenmiştir. Gruplar birbiriyle çakışmayacak biçimde, analizden önce tanımlanmıştır. '
       'Her yaş grubunda cinsiyet karşılaştırmaları 3.10.1’deki testlerle yapılmış ve Benjamini–Hochberg düzeltmesi uygulanmıştır (155). '
       'Cinsiyet ve yaş grubunun ortak etkisi, cinsiyet × yaş grubu etkileşim terimini içeren iki yönlü varyans analiziyle (tip II kareler toplamı) sınanmıştır. '
       'Ana diskriminant fonksiyonunun leave-one-out sınıflamaları yaş gruplarına ayrılarak her grupta kadın, erkek ve toplam doğruluk hesaplanmış; gruplar arasındaki doğruluk farkı ki-kare testiyle karşılaştırılmıştır. Fonksiyon yaş gruplarında yeniden kurulmamıştır.'),
 ('p', 'Biçim farkının hangi bölgede yoğunlaştığını belirlemek için, Procrustes çakıştırması sonrasında kadın ve erkek ortalama konumları arasındaki uzaklık her landmark için ayrı ayrı hesaplanmış; '
       'anlamlılık 10 000 permütasyonla sınanmış ve Benjamini–Hochberg düzeltmesi uygulanmıştır (155). '
       '12 landmark arasındaki 66 mesafenin tamamı EDMA yaklaşımıyla iki biçimde karşılaştırılmıştır: ham mesafe olarak ve centroid büyüklüğüne oranlanarak (151). '
       'Her mesafe için Cohen d hesaplanmış ve çoklu karşılaştırmalar düzeltilmiştir. '
       'Yönlü asimetrinin anlamlılığı, bireylerin sağ–sol farklarının işaretleri rastgele değiştirilerek yapılan permütasyon testiyle; bireysel asimetrinin cinsiyete göre farkı ise Mann-Whitney U testiyle değerlendirilmiştir. '
       'Temel bileşenlerin landmark koordinatlarına yükleri tablo halinde sunulmuş, parametreler arası Pearson korelasyon matrisleri her cinsiyette ayrı ayrı hesaplanmıştır.'),
 ('p', 'Yayımlanmış ortalamalarla karşılaştırmada, bu çalışmanın ölçüm tanımıyla uyumlu ölçüm bildiren bilgisayarlı tomografi çalışmaları kullanılmıştır. '
       'Her parametre için bu çalışmanın ortalaması ile yayımlanmış ortalama, iki örneklem özet istatistiklerinden (ortalama, standart sapma ve birey sayısı) Welch t testiyle karşılaştırılmış (154) ve Benjamini–Hochberg düzeltmesi uygulanmıştır (155). '
       'Kuru kafatası çalışmaları ile ölçümlerini üç boyutlu rekonstrüksiyon yerine tek bir iki boyutlu görüntü üzerinde yapan çalışmalar bu karşılaştırmaya alınmamış; ölçüm tanımı bu çalışmanınkiyle uyumsuz olan ölçümler tabloda gösterilmiş ancak test edilmemiştir.'),
 ('h', '3.10.5. Kullanılan Yazılımlar ve Sürümleri'),
 ('p', 'Segmentasyon, landmark işaretleme ve doğrusal, alansal ve hacimsel ölçümler 3D Slicer’da yapılmıştır (114). '
       'Ölçüm tabloları ve landmark koordinatları üzerinde yürütülen tüm istatistiksel ve geometrik morfometrik analizler Python ' + VER['python'] + ' programlama dilinde (156) yazılan betiklerle gerçekleştirilmiştir. '
       'Bu betiklerde sayısal dizi işlemleri ve Procrustes çakıştırması için NumPy ' + VER['numpy'] + ' (157); istatistiksel testler, dağılım fonksiyonları ve uzaklık hesapları için SciPy ' + VER['scipy'] + ' (158); '
       'veri tablolarının düzenlenmesi için pandas ' + VER['pandas'] + ' (159); varyans analizi, lojistik regresyon ve çoklu karşılaştırma düzeltmesi için statsmodels ' + VER['statsmodels'] + ' (160); '
       'diskriminant analizi, ROC analizi ve çapraz doğrulama için scikit-learn ' + VER['sklearn'] + ' (161); grafikler için matplotlib ' + VER['matplotlib'] + ' (162) kitaplıkları kullanılmıştır.'),
 ('p', 'Aşamalı diskriminant analizi ve ileri aşamalı lojistik regresyon, yaygın kullanılan istatistik paketlerindeki varsayılan ölçütlerle aynı biçimde (diskriminant analizinde Wilks lambda ile giriş için F olasılığı 0,05 ve çıkış için 0,10; lojistik regresyonda giriş için skor testi ve çıkış için Wald testi) programlanmıştır. '
       'Permütasyon ve bootstrap işlemlerinde sabit rastgele sayı tohumları kullanılmış; böylece aynı veriyle her çalıştırmada aynı sonuçlar elde edilmektedir. '
       'Analiz betikleri ve ara çıktılar sürüm denetimiyle saklanmış, Bulgular bölümündeki her sayı bu betiklerin yeniden çalıştırılmasıyla üretilebilmektedir.'),
]
son = SON
for tip, metin in yeni:
    insert_after(son, metin, like=(H if tip == 'h' else P))
    son = metin[:60]
open(F, 'w', encoding='utf-8').write(x)
print('tamam')
