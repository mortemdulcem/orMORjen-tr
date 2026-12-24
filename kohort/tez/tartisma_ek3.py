# Tartisma genisletme 3 (2026-12-23, on kayit 0CR sonuclari). Anahtar: onune eklenecek satir.
EK3 = {}
EK3["H2('ORBİTANIN CİNSİYET TAHMİNİNDEKİ YERİ VE BU ÇALIŞMANIN DOĞRULUĞU')"] = r'''
YENI.update({
 'avent': 'Avent PR, Hughes CE, Garvin HM. Applying posterior probability informed thresholds to traditional cranial trait sex estimation methods. J Forensic Sci. 2022;67(2):440-9. doi:10.1111/1556-4029.14947',
 'bruzek': 'Brůžek J, Santos F, Dutailly B, Murail P, Cunha E. Validation and reliability of the sex estimation of the human os coxae using freely available DSP2 software for bioarchaeology and forensic anthropology. Am J Phys Anthropol. 2017;164(2):440-9. doi:10.1002/ajpa.23282',
 'jerk20': 'Jerković I, Bašić Ž, Anđelinović Š, Kružić I. Adjusting posterior probabilities to meet predefined accuracy criteria: a proposal for a novel approach to osteometric sex estimation. Forensic Sci Int. 2020;311:110273. doi:10.1016/j.forsciint.2020.110273',
 'morrison': 'Morrison GS, Weber P, Basu N, Puch-Solis R, Randolph-Quinney PS. Calculation of likelihood ratios for inference of biological sex from human skeletal remains. Forensic Sci Int Synerg. 2021;3:100202. doi:10.1016/j.fsisyn.2021.100202',
 'knecht': 'Knecht S, Krüger G, Liebenberg L, Ardagna Y, Perrin M, Ouladsine M, et al. Case-specific accuracy in sex estimation from long bones in forensic anthropology: an "accuracy x-factors" approach. Forensic Sci Int. 2026;380:112820. doi:10.1016/j.forsciint.2026.112820',
 'colman18': 'Colman KL, Janssen MCL, Stull KE, van Rijn RR, Oostra RJ, de Boer HH, et al. Dutch population specific sex estimation formulae using the proximal femur. Forensic Sci Int. 2018;286:268.e1-268.e8. doi:10.1016/j.forsciint.2017.12.029',
 'pilmann': 'Pilmann Kotěrová A, Santos F, Bejdová Š, Rmoutilová R, Attia MH, Habiba A, et al. Prioritizing a high posterior probability threshold leading to low error rate over high classification accuracy: the validity of MorphoPASSE software for cranial morphological sex estimation in a contemporary population. Int J Legal Med. 2024;138(4):1759-68. doi:10.1007/s00414-024-03215-1',
 'toy': 'Toy S, Secgin Y, Oner Z, Turan MK, Oner S, Senol D. A study on sex estimation by using machine learning algorithms with parameters obtained from computerized tomography images of the cranium. Sci Rep. 2022;12(1):4278. doi:10.1038/s41598-022-07415-w',
 'meralacta': 'Meral O, Meydan R, Toklu BB, Kaya A, Karadayi B, Acar T. Estimation of sex from computed tomography images of skull measurements in an adult Turkish population. Acta Radiol. 2022;63(11):1513-21. doi:10.1177/02841851211044978',
 'oner25': 'Oner S, Secgin Y, Saban Erkartal H, Toy S, Oner Z. Sex prediction using geometric morphometry with parameters obtained from the orbit, nasal bone and pyriforme aperture. Int J Morphol. 2025;43(4):1415-20. doi:10.4067/s0717-95022025000401415',
 'asb090': 'AAFS Academy Standards Board. ANSI/ASB Standard 090: standard for sex estimation in forensic anthropology. 1st ed. Colorado Springs (CO): American Academy of Forensic Sciences; 2019.',
 'harrell': 'Harrell FE Jr, Lee KL, Mark DB. Multivariable prognostic models: issues in developing models, evaluating assumptions and adequacy, and measuring and reducing errors. Stat Med. 1996;15(4):361-87. doi:10.1002/(SICI)1097-0258(19960229)15:4<361::AID-SIM168>3.0.CO;2-4',
 'brier': 'Brier GW. Verification of forecasts expressed in terms of probability. Mon Weather Rev. 1950;78(1):1-3.',
 'cox58': 'Cox DR. Two further applications of a model for binary regression. Biometrika. 1958;45(3-4):562-5.',
 'brummer': 'Brümmer N, du Preez J. Application-independent evaluation of speaker detection. Comput Speech Lang. 2006;20(2-3):230-75.',
 'wilson27': 'Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-12.',
 'adams16': 'Adams DC. Evaluating modularity in morphometric data: challenges with the RV coefficient and a new test measure. Methods Ecol Evol. 2016;7(5):565-72. doi:10.1111/2041-210X.12511',
 'collyer': 'Collyer ML, Sekora DJ, Adams DC. A method for analysis of phenotypic change for phenotypes described by high-dimensional data. Heredity. 2015;115(4):357-65. doi:10.1038/hdy.2014.75'})
'''
EK3["H2('ÖRNEKLEM VE GÖRÜNTÜLEME PROTOKOLÜNÜN LİTERATÜRLE KARŞILAŞTIRILMASI')"] = r'''
H2('META-ANALİZ IŞIĞINDA BU ÇALIŞMANIN DOĞRULUĞU')
P('Bilgisayarlı tomografide orbita morfometrisiyle cinsiyet tahminini inceleyen çalışmaların sistematik derleme ve meta-analizinde 11 çalışma derlemeye alınmış, bunların 8’i nicel sentezde kullanılmıştır ' + c('newman') + '. '
  'Tek tek çalışmalarda doğrusal ölçümlerin doğruluğu %50,00 ile %83,77 arasında değişmiş; biorbital genişlik için havuzlanmış duyarlılık %71,65, özgüllük %65,95 ve doğruluk %68,14, orbital yükseklik için sırasıyla %62,98, %65,78 ve %64,02 bulunmuştur ' + c('newman') + '. '
  'Aynı meta-analizde tanısal başarımın popülasyonlar ve ölçüm protokolleri arasında farklılık gösterdiği belirtilmiştir ' + c('newman') + '.')
P('Bu çalışmada tek değişkenli fonksiyonlarda biorbital genişliğin (ektokonşiyon–ektokonşiyon) doğruluğu %73,8 ile meta-analizin havuzlanmış değerinin biraz üzerinde, orbital yüksekliğinki %59,0–63,1 ile havuzlanmış değere yakındır; çok değişkenli fonksiyonun %80,9’luk doğruluğu ise meta-analizde tek tek çalışmalar için bildirilen aralığın üst bölümünde, havuzlanmış değerlerin yaklaşık 13–17 puan üzerindedir. '
  'Bu fark, tek bir doğrusal ölçüm yerine hacim, apertür alanı ve kenar kalınlığı gibi farklı bilgi taşıyan ölçümlerin birlikte kullanılmasının katkısını göstermektedir.')
P('Türk popülasyonunda kafatasının bütününe ait ölçümlerle daha yüksek doğruluklar bildirilmiştir. 300 erkek ve 300 kadının bilgisayarlı tomografisinde maksimum kraniyal uzunluk ve genişlik, bimastoid, bizigomatik ve bigonial çaplarla kurulan diskriminant fonksiyonu %88 doğruluk vermiştir ' + c('meralacta') + '. '
  'Kraniyum ve mandibuladan alınan 25 parametreyle makine öğrenmesi algoritmalarının sınandığı bir çalışmada en yüksek doğruluk lojistik regresyonla %90 olarak elde edilmiştir ' + c('toy') + '. '
  '25–65 yaş arasındaki 326 bireyin bilgisayarlı tomografi anjiyografisinde orbita, nazal kemik ve piriform apertürden alınan 19 landmarkla yapılan geometrik morfometri çalışmasında diskriminant analiziyle %96,01 doğruluk bildirilmiştir ' + c('oner25') + '. '
  'Bu çalışmalar orbitanın tek başına değil, yüzün ve kafatasının komşu bölgeleriyle birlikte değerlendirildiğinde daha yüksek doğruluk sağlandığını göstermektedir.')
'''
EK3["H2('ÖRNEKLEM BÜYÜKLÜĞÜ VE İSTATİSTİKSEL GÜÇ')"] = r'''
H2('SONSAL OLASILIK EŞİKLERİ, KALİBRASYON VE OLABİLİRLİK ORANI')
P('Geleneksel kraniyal özelliklerle yapılan cinsiyet tahmininde sonsal olasılığa dayalı eşiklerin doğruluğa etkisini inceleyen bir çalışmada, 0,85 ve üzerindeki eşiklerin doğruluğu bazı eşiklerde %92’nin üzerine çıkardığı ve örneklemin büyük bölümünü sınıflamaya devam ettiği, 0,75’in altındaki olasılıkların ise şans düzeyinden anlamlı olarak yüksek doğruluk sağlamadığı ve “belirlenemedi” olarak raporlanması gerektiği bildirilmiştir ' + c('avent') + '. '
  'Kalça kemiği ölçümlerine dayanan DSP2 yönteminde 0,95 eşiği sınıflama eşiği olarak kabul edilmiş, bu değerin altındaki tahminler belirsiz sayılmıştır ' + c('bruzek') + '. '
  'Buna karşılık sabit bir eşik yerine önceden belirlenen %95 doğruluğa ulaşacak biçimde eşiğin ayarlanmasıyla, 0,95 eşiğine göre bireylerin daha büyük bir bölümünün sınıflanabileceği gösterilmiştir ' + c('jerk20') + '.')
P('Bu çalışmada diskriminant fonksiyonunda olasılığı 0,50–0,75 arasında kalan bireylerin doğruluğu %63,9, 0,75–0,85 arasında kalanlarınki %76,9, 0,85–0,95 arasında kalanlarınki %87,4 ve 0,95 ve üzerindekilerinki %96,9 bulunmuştur. '
  'Bu örüntü, kraniyal özellikler için bildirilen aralık yaklaşımıyla ' + c('avent') + ' uyumludur: 0,75’in altındaki olasılıklarda doğruluk şansa yakın kalmakta, 0,85’in üzerinde adli kullanım için kabul edilebilir düzeye ulaşmaktadır. '
  'Önceden belirlenen %95 doğruluk ölçütü ' + c('jerk20') + ' bu çalışmanın diskriminant fonksiyonunda 0,90 eşiğinde karşılanmış ve bu eşikte bireylerin %41,2’si sınıflanmıştır; bu oran 0,95 eşiğindeki %24,9’dan belirgin olarak yüksektir. '
  'Kraniyal morfolojik özelliklerin üç boyutlu bilgisayarlı tomografi modellerinde değerlendirildiği bir çalışmada 0,95 eşiğinde gözlemcilere göre %97,9 ve %93,3 doğruluk elde edilmiş, ancak tahmin bireylerin yalnızca %54’ünde ve %66’sında yapılabilmiştir ' + c('pilmann') + '. '
  'Uzun kemiklerle yapılan geniş bir çalışmada da eşiğin 0,7’nin üzerine çıkarılmasının hata oranlarını belirgin biçimde azalttığı bildirilmiştir ' + c('knecht') + '.')
P('Bir eşiğin anlamlı olabilmesi için olasılıkların kalibre olması, yani 0,90 olasılık verilen bireylerin gerçekten yaklaşık %90’ının erkek olması gerekir. Bu çalışmada kalibrasyon eğimi diskriminant fonksiyonunda 0,899, lojistik regresyonda 0,924, kesişim sıfıra yakın bulunmuştur; eşit sayılı on olasılık diliminde gözlenen erkek oranının Wilson %95 güven aralığı ' + c('wilson27') + ' diskriminant fonksiyonunda dilimlerin tamamında, lojistik regresyonda dokuzunda tahmin edilen olasılığı kapsamıştır. '
  'Bootstrap ile yapılan iyimserlik düzeltmesinde lojistik regresyonun eğri altında kalan alanı 0,899’dan 0,891’e inmiştir; bu küçük fark, modelin bu örnekleme aşırı uyum göstermediğini doğrulamaktadır.')
P('Adli antropolojide sonsal olasılığa bir eşik uygulanarak sınıflama yapılması ve 0,05–0,95 arasındaki sonuçların belirsiz sayılması yaygın olmakla birlikte, bu “uçurumdan düşme” yaklaşımı yerine adli bilimlerin diğer alanlarında kullanılan olabilirlik oranı çerçevesinin uygulanması önerilmiştir; bu yaklaşımda yaygın kullanılan diskriminant ve lojistik modellerin çıktısı yalnızca farklı biçimde yorumlanır ' + c('morrison') + '. '
  'Bu çalışmada eşit önsel olasılık altında hesaplanan olabilirlik oranları erkeklerin %34,7’sinde 10’un üzerinde, kadınların %36,5’inde 0,1’in altındadır; kanıtın yanlış cinsiyeti 10 kattan fazla desteklediği birey oranı her iki cinsiyette %1,5’tir. '
  'Olabilirlik oranıyla raporlama, önsel olasılığın (örneğin olay yerindeki erkek ve kadın oranının) bilirkişinin değil karar vericinin alanında kaldığını açıkça gösterir. '
  'Bu çalışmada erkek önsel olasılığı 0,30 ya da 0,70 alındığında sınıflamanın önselin yönüne kaydığı gösterilmiştir; bu nedenle bilirkişi raporunda eşit önselle hesaplanan olasılığın yanında olabilirlik oranının da verilmesi, farklı olay bağlamlarında sonucun yeniden yorumlanmasına olanak tanıyacaktır.')

H2('ÖLÇÜM HATASI VE MODELİN GENELLENEBİLİRLİĞİ')
P('Ölçüm hatasının sınıflamaya etkisini gösteren duyarlılık analizinde, ölçümlere ortalamanın %2,5’i büyüklüğünde rastgele hata eklendiğinde doğruluk 2,4 puan azalmış, %5 hata düzeyinde 6,6 puan, %10 düzeyinde 14,6 puan azalmıştır. '
  '0,95 eşiğinde kesin karar verilen bireylerdeki doğruluk %2,5 hata düzeyine kadar %95’in üzerinde kalmıştır. '
  'Bilgisayarlı tomografiden yapılan kraniometrik ölçümlerde gözlemci içi teknik ölçüm hatasının 0,46–0,77 mm olduğu ve en yüksek hata oranlarının orbital yükseklik, orbital genişlik ve interorbital genişlikte görüldüğü bildirilmiştir ' + c('stull') + '. '
  'Bu büyüklükteki bir hata, ortalama 40 mm dolayındaki orbital genişlik için yaklaşık %1–2’lik bir hataya karşılık gelmektedir; duyarlılık analizine göre bu düzeyde bir hata fonksiyonun doğruluğunu ancak 1–2 puan düşürecektir.')
P('Bir sınıflama fonksiyonunun bağımsız bir test örnekleminde sınanması, yöntem doğrulamasının önemli bir basamağıdır. Hollanda popülasyonuna özgü cinsiyet formüllerinin klinik bilgisayarlı tomografiden geliştirildiği bir çalışmada modeller 86 bireylik bir eğitim kümesinde kurulmuş ve 28 bireylik bağımsız bir test kümesinde doğrulanmıştır ' + c('colman18') + '. '
  'Bu çalışmada örneklem 200 kez rastgele eğitim ve test kümelerine ayrılmış; altı değişkenli fonksiyonun test kümelerindeki ortalama doğruluğu %80,5, değişken seçiminin her eğitim kümesinde baştan yapıldığı iç içe doğrulamada %79,3 bulunmuştur. '
  'Bu değerlerin leave-one-out doğruluğuna yakın olması, aşamalı değişken seçiminin doğruluğu yapay olarak yükseltmediğini göstermektedir. Ancak tekrarlı bölme aynı örneklem içinde yapıldığından, başka bir merkezden ve farklı bir tarayıcıdan elde edilen bir örneklemde dış doğrulama, gelecek çalışmalar için önerilen bir basamak olarak kalmaktadır.')
'''
EK3["H2('ASİMETRİ')"] = r'''
P('Büyüklük ile biçimin cinsiyet tahminine katkısı ayrı ayrı incelendiğinde, yalnız büyüklükle (log centroid büyüklüğü) %71,5, yalnız biçimle %80,4, allometriden arındırılmış biçimle %80,2 ve biçim ile büyüklüğün birlikte kullanıldığı formla %83,2 doğruluk elde edilmiştir. '
  'Büyüklüğe bağlı biçim değişiminin, yani allometrinin, biçim analizinde ayrıca değerlendirilmesi gerektiği bilinmektedir ' + c('klingenberg16') + '. '
  'Bu çalışmada allometrik eğim iki cinsiyette farklı bulunmamış (cinsiyet × büyüklük etkileşimi, kalıntı permütasyonu ' + c('collyer') + ' ile p=0,619) ve allometrinin çıkarılması biçimin sınıflama gücünü neredeyse hiç değiştirmemiştir. '
  'Yani ham boyutlardaki farkın bir kısmı büyüklükten gelse de ölçekten arındırılmış biçimdeki cinsiyet farkı allometriyle açıklanmamaktadır. Bosna popülasyonunda orbital bölgenin geometrik morfometrisinde de büyüklük etkisi dışlandığında yalnız biçimle yüksek doğruluk bildirilmiştir ' + c('ajanovic') + '.')
P('Kovaryans oranıyla yapılan modülerlik analizinde ' + c('adams16') + ', orbita girişinin medial noktaları (dacryon ve maxillofrontale) ile lateral ve dikey noktaları arasında anlamlı modülerlik bulunmuş, üst ve alt noktalar arasında bulunmamıştır. '
  'Medial noktalar nazal ve etmoidal yapılara komşudur; lateral ve dikey noktalar ise frontal ve zigomatik kemiklerin oluşturduğu kenara aittir. Modülerlik bulgusu, bu iki bölgenin görece bağımsız değiştiğini ve cinsiyet tahmininde her iki bölgeden ölçüm alınmasının farklı bilgi sağladığını düşündürmektedir. '
  'Orbita için modül düzeyinde cinsel dimorfizm analizine literatürde rastlanmamıştır.')
'''
EK3["H2('YAŞLANMA VE ORBİTA KEMİĞİNİN YENİDEN YAPILANMASI')"] = r'''
P('Yaşın sınıflamaya etkisi ayrıca lojistik regresyonla sınanmıştır. Modele yaşın eklenmesi uyumu anlamlı olarak iyileştirmiş, ancak leave-one-out doğruluğunu değiştirmemiştir (her iki modelde %81,4); ölçümlerle yaş arasındaki etkileşimler ise anlamlı bulunmamıştır (p=0,441). '
  'Başka bir deyişle, ölçümlerin cinsiyeti ayırt etme biçimi yaşla değişmemektedir ve fonksiyon yaşı bilinmeyen kalıntılara da uygulanabilir. Yaş eklendiğinde 18–24 yaş grubunda doğruluk %78,0’dan %79,7’ye yükselmiş, diğer gruplarda değişim 1,1 puanı geçmemiştir.')
'''
EK3["H2('BİLİRKİŞİLİK, HATA ORANI VE YÖNTEMİN MAHKEMEYE SUNULMASI')"] = r'''
P('Parçalı kalıntılar için ölçüm gruplarına göre kurulan alt fonksiyonlar, bu çalışmanın Bulgular bölümünde ayrıca verilmiştir. Yalnız sol orbitanın on ölçümüyle %81,2, yalnız sağ orbitanınkiyle %79,4 doğruluk elde edilmiş; hacim gerektirmeyen ve kuru kemik üzerinde de alınabilecek on üç ölçümle doğruluk %79,4 olmuştur. '
  'Yalnız kenar kalınlıklarıyla doğruluk %61,8’de kalmış ve bu fonksiyon hiçbir bireyde 0,95 eşiğine ulaşmamıştır; kenar kalınlıkları tek başına değil, diğer ölçümlerle birlikte kullanıldığında anlamlı katkı sağlamaktadır. '
  'Eksik kalıntılarda hangi ölçümlerin bulunduğuna göre güvenilirliğin değiştiği ve olguya özgü güvenilirlik değerlendirmesinin gerektiği uzun kemikler için de gösterilmiştir ' + c('knecht') + '.')
'''
EK3["H2('CİNSİYET TAHMİNİNİN ETİK BOYUTU')"] = r'''
P('Adli antropolojide cinsiyet tahmini için asgari gereklilikler ayrı bir standartta tanımlanmıştır ' + c('asb090') + '. '
  'Bu çalışmada yöntemin bu gerekliliklere uygun olarak raporlanabilmesi için ölçüm tanımları, fonksiyon katsayıları, cinsiyete göre ayrı doğruluklar, sonsal olasılık eşiklerine göre doğruluk ve sınıflanan oran, kalibrasyon ve olabilirlik oranları birlikte sunulmuştur.')
'''
