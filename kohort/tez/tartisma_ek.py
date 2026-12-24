EK = {}
EK['REFS'] = r'''
MEVCUT.update({'berg': 10, 'oruc': 4, 'interpol': 5, 'deboer': 14, 'cappella': 15, 'christensen_ab': 17, 'pirinc': 20, 'kontio': 21, 'treece10': 22, 'colman17': 25, 'dursun': 28, 'otu': 30, 'tseng': 31,
  'doube': 32, 'ceker': 34, 'akinci': 38, 'varol': 39, 'hanson': 41, 'sentucq': 45, 'jansen': 48, 'walker22': 53, 'deveci': 54, 'pan': 55, 'erdogan': 57, 'shearer': 59, 'daboul': 60,
  'wang24': 65, 'walker08': 67, 'dereli': 74, 'triant': 81, 'phant': 82, 'taskin': 83, 'can': 89, 'packir': 91, 'ozdik': 92, 'graillon': 95, 'husmann': 96, 'sarkar': 97, 'hierl': 98,
  'hashem': 99, 'acar19': 101, 'humphrey': 102, 'goldman07a': 103, 'christe': 104, 'goldman07b': 105, 'goldman08': 106, 'uldin': 107, 'friedli': 108, 'weber01': 110, 'carew': 111,
  'colman19': 113, 'fedorov': 114, 'rolfe': 115, 'shyu': 118, 'chepurnyi': 119, 'kormi': 120, 'hamwood': 121, 'porto': 122, 'spoor': 124, 'treece15': 125, 'gillot': 137, 'hofmann': 146})
YENI.update({
 'adel': 'Adel R, Ahmed HM, Hassan OA, Abdelgawad EA. Assessment of craniometric sexual dimorphism using multidetector computed tomographic imaging in a sample of Egyptian population. Am J Forensic Med Pathol. 2019;40(1):19-26. doi:10.1097/PAF.0000000000000439',
 'mustafa': 'Mustafa A, Abusamra H, Kanaan N, Alsalem M, Allouh M, Kalbouneh H. Morphometric study of the facial skeleton in Jordanians: a computed tomography scan-based study. Forensic Sci Int. 2019;302:109916. doi:10.1016/j.forsciint.2019.109916',
 'andrades': 'Andrades P, Cuevas P, Hernández R, Danilla S, Villalobos R. Characterization of the orbital volume in normal population. J Craniomaxillofac Surg. 2018;46(4):594-9. doi:10.1016/j.jcms.2018.02.003'})
def mE_(c): return H0[H0.E][c].mean()
def mK_(c): return H0[~H0.E][c].mean()
'''
EK['ORNEKLEM_YONTEM'] = r'''
H2('ÖRNEKLEM VE GÖRÜNTÜLEME PROTOKOLÜNÜN LİTERATÜRLE KARŞILAŞTIRILMASI')
P('Bu çalışmanın örneklemi, 18–65 yaş arasındaki 196 erkek ve 197 kadından oluşmaktadır. Orbita ölçümleriyle cinsiyet tahmini yapan bilgisayarlı tomografi çalışmalarında örneklem büyüklüğü ve yaş aralığı geniş bir dağılım göstermektedir ({T:litcal}). '
  'Türk popülasyonunda en büyük örneklem 21–50 yaş arasındaki 600 bireyle Meral ve arkadaşlarına aittir ' + c('meral') + '; Bursa’da 23–65 yaş arasındaki 414 birey ' + c('kocaman') + ', Ankara’da 280 birey ' + c('kaplanoglu') + ' ve İzmir’de 18–45 yaş arasındaki 400 birey ' + c('ekizoglu') + ' incelenmiştir. '
  'Bazı Türk çalışmalarında yaş aralığı geniştir: Konya’da 3 ay ile 90 yaş arasındaki 200 bireyi kapsayan çalışmanın örnekleminde çocuklar da yer almaktadır ' + c('pirinc') + ', İzmir’deki bilgisayarlı tomografi anjiyografisi çalışmasında ise 13–86 yaş arasındaki bireyler incelenmiştir ' + c('kaya') + '. '
  'Bu çalışmada yaş aralığı 18–65 yıl ile sınırlandırılmış; 18 yaşından küçük ve 65 yaşından büyük bireyler örnekleme alınmamıştır.')
P('Görüntüleme protokolleri de çalışmalar arasında farklıdır. Türk çalışmalarında kesit kalınlığı Adana’da 0,5 mm ' + c('erdem23') + ', Konya’da 0,625 mm ' + c('acar19') + ', Ankara’da 2 mm ' + c('kaplanoglu') + ', İstanbul’da 3 mm’dir ' + c('ozdik') + '; son çalışmada orbita hacmi segmentasyonla değil elipsoid formülüyle hesaplanmıştır ' + c('ozdik') + '. '
  'Hırvatistan’da kesit kalınlığı 1 mm’nin altında tutulmuş ' + c('kresic') + ', Bosna’daki geometrik morfometri çalışmasında ise bilgisayarlı tomografi yerine kuru kafataslarının yapılandırılmış ışıkla taranmasından elde edilen modeller kullanılmıştır ' + c('ajanovic') + '. '
  'Çok kesitli bilgisayarlı tomografi çalışmalarının çoğunda uygun teknik parametrelerin yayımlanmadığı, bunun tekrarlanabilirliği azalttığı ve çalışmalar arası karşılaştırmayı sınırladığı belirtilmiştir ' + c('uldin') + '. '
  'Bu çalışmada tüm olgular aynı kesit kalınlığı (1,25 mm) ve aynı rekonstrüksiyon kerneliyle incelenmiş, görüntüleme parametreleri Gereç ve Yöntem bölümünde ayrıntılı olarak verilmiştir.')
_lit = [
 ['Bu çalışma', 'Türkiye (Ankara)', '393 (196/197)', '18–65', 'ÇKBT, 1,25 mm; 3D Slicer', 'ADA %80,9; LR %81,4 (LOO)'],
 ['Meral ve ark. ' + c('meral'), 'Türkiye', '600 (300/300)', '21–50', 'BT', 'ADA %73'],
 ['Kocaman Aslantürk ' + c('kocaman'), 'Türkiye (Bursa)', '414 (198/216)', '23–65', 'ÇKBT; 3D Slicer', 'LR %78,3'],
 ['Dursun Kalkan ve ark. ' + c('dursun'), 'Türkiye', '200 (100/100)', '20–75', 'ÇKBT, 0,5–0,625 mm', 'QDA %86 (7 kraniyal ölçüm)'],
 ['Ekizoglu ve ark. ' + c('ekizoglu'), 'Türkiye (İzmir)', '400', '18–45', 'Kraniyal BT', 'LR %87,0–87,5 (4 kraniyal ölçüm)'],
 ['Kaya ve ark. ' + c('kaya'), 'Türkiye (İzmir)', '112 (60/52)', '13–86', '3B BT anjiyografi, 0,6 mm', 'E %80,0; K %69,2'],
 ['Erdem ve ark. ' + c('erdem23'), 'Türkiye (Adana)', '126 (56/70)', '18–85', 'ÇKBT, 0,5 mm; 3D Slicer', '–'],
 ['Erdem ' + c('erdem25'), 'Türkiye (Adana)', '240 (120/120)', 'Erişkin', 'ÇKBT, 3B model', '–'],
 ['Kaplanoglu ve ark. ' + c('kaplanoglu'), 'Türkiye (Ankara)', '280', '≥20', '3B BT, 2 mm', '–'],
 ['Pirinç ve ark. ' + c('pirinc'), 'Türkiye (Konya)', '200 (94/106)', '3 ay–90', 'ÇKBT, 0,625 mm kolimasyon', '–'],
 ['Otu ve ark. ' + c('otu'), 'Türkiye (İstanbul)', '150 (75/75)', '≥20', '3B BT', '–'],
 ['Ozdikici ve ark. ' + c('ozdik'), 'Türkiye (İstanbul)', '302 (158/144)', '20–76', 'BT, 3 mm', '–'],
 ['Krešić ve ark. ' + c('kresic'), 'Hırvatistan', '414 (214/200)', 'Erişkin', 'ÇKBT, <1 mm', 'ADA %73,45'],
 ['Scarlat ve Curca ' + c('scarlat'), 'Romanya', '163 (78/85)', 'Erişkin', 'BT; 10 landmark', '%76,7 (biçim + büyüklük, LOO)'],
 ['Ajanović ve ark. ' + c('ajanovic'), 'Bosna', '211 kafatası (139/72)', 'Erişkin', 'Kuru kafatası, 3B tarama', 'E %86,33; K %88,89 (biçim)'],
 ['Balaban Djurević ve ark. ' + c('balaban'), 'Bosna-Hersek', '77 (51/26)', '24–86', 'ÇKBT (64 kesit)', '–'],
 ['Graillon ve ark. ' + c('graillon'), 'Fransa', '75 (33/42)', '–', '3B orbita modeli', '%77,3'],
 ['Kontio ve ark. ' + c('kontio'), 'Ukrayna', '174 (91/83)', '18–74', 'BT, 0,68 mm; otomatik', '–'],
 ['Triantafyllou ve ark. ' + c('triant'), 'Yunanistan', '92 kafatası (35/57)', 'Bilinmiyor', 'Kuru kafatası', 'Rastgele orman %68'],
 ['Packirisamy ve ark. ' + c('packir'), 'Suudi Arabistan', '456 (228/228)', '18–58', '3B BT', 'ADA %92,1'],
 ['Adel ve ark. ' + c('adel'), 'Mısır', '150 (80/70)', '18–60', 'ÇKBT', 'ADA %80 (6 kraniyal ölçüm)'],
 ['Mustafa ve ark. ' + c('mustafa'), 'Ürdün', '500 (240/260)', '–', 'BT', '%58,8'],
 ['Botwe ve ark. ' + c('botwe'), 'Gana', '350 (183/167)', '18–93', '3B BT (640 kesit)', '–'],
]
TB('litcal', 'Orbita ölçümleriyle cinsiyet farkını inceleyen bilgisayarlı tomografi ve üç boyutlu model çalışmalarının özellikleri', ['Çalışma', 'Popülasyon', 'n (E/K)', 'Yaş (yıl)', 'Görüntüleme', 'Cinsiyet tahmini doğruluğu'], _lit,
   'ÇKBT: çok kesitli bilgisayarlı tomografi; ADA: diskriminant analizi; LR: lojistik regresyon; QDA: kuadratik diskriminant analizi; LOO: leave-one-out çapraz doğrulama. “–”: kaynakta sınıflama doğruluğu bildirilmemiş. Doğruluk değerleri kaynakların bildirdiği biçimde verilmiştir; çapraz doğrulama yapılıp yapılmadığı çalışmalar arasında farklıdır.', oran=[2.6, 1.6, 1.4, 0.9, 2.0, 2.2])

H2('YÖNTEMİN DEĞERLENDİRİLMESİ')
H3('Bilgisayarlı Tomografi ve Sanal Antropoloji')
P('Sanal antropoloji, anatomik yapıların fiziksel olarak erişilemeyen iç kısımlarındaki bilgiyi görünür ve ölçülebilir kılan bir yaklaşım olarak tanımlanmıştır; gizli yapılar dahil tüm yapılara erişim, sanal nesnelerin kalıcı olarak saklanabilmesi, ölçümlerin doğruluğu ve tekrarlanabilirliği ile ileri morfometrik analiz için veri sağlaması bu yaklaşımın üstünlükleri olarak sayılmıştır ' + c('weber01') + '. '
  'Sayısal görüntülerin kalıcılığı, yöntemlerin tekrarlanabilirliği ve verinin daha nesnel incelemeler için paylaşılabilmesi de sanal incelemenin üstünlükleri arasında gösterilmiştir ' + c('uldin') + '. '
  'Bilgisayarlı tomografi temassız ve invaziv olmayan bir yöntem olduğundan kalıntıların paketten çıkarılmasını, temizlenmesini ya da maserasyonunu gerektirmez ' + c('carew') + '.')
P('Avrupa ülkelerinin neredeyse tamamında adli antropolojik yöntemleri geliştirmek ve doğrulamak için çağdaş iskelet koleksiyonu bulunmadığı, yasal, etik ve pratik nedenlerin bu koleksiyonların oluşturulmasını engellediği belirtilmiştir ' + c('colman17') + '. '
  'Aynı çalışmada hastalardan elde edilen anonim bilgisayarlı tomografi görüntülerinin bol olduğu ve büyük, temsil gücü yüksek bir sanal iskelet koleksiyonunun görece kısa sürede oluşturulabileceği vurgulanmış; farklı segmentasyon ve görüntüleme koşullarında pelvisin %97’den fazla noktasında noktadan noktaya uzaklık değişiminin 2 mm’nin altında kaldığı gösterilmiştir ' + c('colman17') + '. '
  'Bu çalışma da hastane arşivindeki klinik bilgisayarlı tomografi görüntülerinden 393 bireylik çağdaş bir sanal referans örneklemi oluşturmuştur.')
P('Bilgisayarlı tomografi ölçümlerinin kuru kemik ölçümleriyle uyumu farklı çalışmalarda sınanmıştır. Kuru iskelet elemanlarından ve yumuşak dokulu ya da dokusuz bilgisayarlı tomografi görüntülerinden alınan osteometrik ölçümlerin genellikle 2 mm içinde uyumlu olduğu ve bilgisayarlı tomografi görüntülerinin osteometrik veri toplamak için kabul edilebilir bir kaynak olduğu bildirilmiştir ' + c('stull') + '. '
  'Aynı çalışmada kraniometrik değişkenlerde gözlemci içi teknik ölçüm hatası 0,46–0,77 mm bulunmuş, en yüksek hata oranları ise orbital yükseklik, orbital genişlik ve interorbital genişlikte görülmüştür ' + c('stull') + '. '
  'Kuru kemik ve çok kesitli bilgisayarlı tomografi görüntüleri üzerinde yapılan cinsiyet sınıflamalarının anlamlı farklılık göstermediği ' + c('jerkovic') + ', bilgisayarlı tomografiden üretilen sanal modellerin kaynak kemiklere göre ortalama −0,4 ile 1,2 mm arasında fark gösterdiği bildirilmiştir ' + c('carew') + '. '
  'Buna karşılık klinik bilgisayarlı tomografi modellerinin optik tarayıcıyla elde edilen altın standart modellerden 0,64–0,88 mm büyük olduğunu ve segmentasyon ile landmark tanıma hatalarının toplamının önemli olabileceğini gösteren bir çalışma da bulunmaktadır ' + c('colman19') + '. '
  'Bu nedenle bu çalışmanın ölçüm değerleri kuru kafatası ölçümleriyle doğrudan değil, bilgisayarlı tomografi ile yapılan çalışmalarla karşılaştırılmıştır.')
H3('Görüntüleme Parametrelerinin Ölçümlere Etkisi')
P('Bilgisayarlı tomografide vokselin z boyutu kesit kalınlığına karşılık gelir; x ve y boyutları ise tarama alanına ve matris büyüklüğüne bağlıdır ' + c('goldman07a') + '. '
  'İnce kesitler kısmi hacim çizgilenmelerini azaltır ve kesit içi çözünürlüğe denk, yüksek kaliteli üç boyutlu rekonstrüksiyonlar elde edilmesini sağlar ' + c('goldman08') + '. '
  'Kısmi hacim etkisinde iki farklı malzeme içeren bir voksel, bu malzemelerin katkı oranına göre ağırlıklandırılmış ara bir yoğunluk değeri alır ' + c('christe') + '. '
  'Kemik gibi kenarları ve küçük ayrıntıları olan yapılarda bulanıklık gürültüden daha çok sorun yarattığı için keskin rekonstrüksiyon filtreleri tercih edilmektedir ' + c('goldman07b') + '.')
P('Kesit kalınlığı ve pencere ayarı orbita ölçümlerini doğrudan etkileyebilmektedir. Otomatik orbita segmentasyonunda 1 mm veya daha ince kesitlerin 2 mm ve üzeri kesitlere göre anlamlı olarak daha iyi tekrarlanabilirlik sağladığı ' + c('kormi') + ', kemik penceresinden yapılan rekonstrüksiyonun aynı görüntünün yumuşak doku penceresinden yapılana göre ortalama 1 mL daha büyük hacim verdiği gösterilmiştir ' + c('sigron') + '. '
  'Farklı eşiklerle üretilen kafa tabanı yüzey modelleri arasındaki uzaklığın eşikler arasındaki fark büyüdükçe arttığı da bildirilmiştir ' + c('friedli') + '. '
  'Bu çalışmada tüm olgularda aynı kesit kalınlığı, aynı rekonstrüksiyon kerneli ve sabit pencere ayarı kullanılmış; böylece bu kaynaklardan gelebilecek farklılıklar olgular arasında eşit tutulmuştur.')
H3('Landmark İşaretleme')
P('Landmark verisi toplamada altın standardın hâlâ eğitimli bir uzmanın elle işaretlemesi olduğu, ancak elle işaretlemenin zaman ve emek gerektirdiği ve gözlemci içi ve gözlemciler arası yanlılığa açık olduğu belirtilmiştir ' + c('porto') + '. '
  'Tarayıcılarla elde edilen landmark verilerinde hata kaynakları ' + c('shearer') + ' ve üç boyutlu landmarklarda operatörler arası yanlılığın büyük veri setlerindeki etkisi ayrıca incelenmiştir ' + c('daboul') + '. '
  'Bu çalışmada tüm landmarklar tek bir araştırmacı tarafından, her olguda aynı yazılım, aynı görüntüleme ayarları ve aynı işaretleme sırasıyla elle işaretlenmiştir. Böylece operatörler arası yanlılık ortadan kaldırılmış, işaretleme ölçütleri olgular arasında sabit tutulmuştur.')
P('3D Slicer, tıbbi görüntü hesaplama için geliştirilmiş, ücretsiz ve açık kaynaklı bir yazılımdır ve belirli bir donanıma bağlı değildir ' + c('fedorov') + '. '
  'Yazılımın eklentisi olan SlicerMorph, üç boyutlu landmark işaretleme ve landmark tabanlı geometrik morfometri modülleri sunmaktadır ' + c('rolfe') + '. '
  'Türk popülasyonunda orbita ölçümlerinin 3D Slicer ile yapıldığı başka çalışmalar da bulunmaktadır ' + c('erdem23', 'kocaman') + '. '
  'Açık kaynaklı bir yazılımın kullanılması, bu çalışmanın yönteminin başka merkezlerde ek maliyet olmaksızın yinelenebilmesini sağlamaktadır.')
H3('Segmentasyon ve Hacim Sınırları')
P('Orbita hacminin belirlenmesinde en çok bilgisayarlı tomografi görüntülerinin elle segmentasyonu kullanılmakta ve bu yöntem altın standart kabul edilmekle birlikte zaman alıcı ve operatör hatalarına duyarlı bulunmaktadır ' + c('sentucq') + '. '
  'Kemik orbitanın çok sayıda delik ve fissür içeren, duvarları çok ince bir piramit olması tekrarlanabilirliği özellikle elle yapılan yöntemlerde azaltabilmektedir ' + c('sentucq') + '. '
  'Orbitanın anatomik bir ön sınırı yoktur, arka sınırı ise optik kanal ve fissürler nedeniyle karmaşıktır ' + c('jansen') + '; ön sınırın nasıl belirleneceği araştırmacıya bağlıdır ' + c('sentucq') + '. '
  'Orbitanın ön kısmı en geniş çapa sahip olduğundan, bu bölgedeki küçük farklar bile hacim ölçümünde en büyük sapmaya yol açar ' + c('jansen') + '.')
P('Ön sınır tanımının hacmi ne ölçüde değiştirdiği Tayvanlı erişkinlerde gösterilmiştir: medial ve lateral kenar noktalarından kurulan sınırla erkeklerde sol ve sağ hacim 24,3 ve 24,7 mL, kadınlarda 21,0 ve 21,1 mL bulunurken, yalnız iki lateral kenarı birleştiren çizgiyle değerler erkeklerde 19,0 ve 19,1 mL, kadınlarda 16,0 ve 16,1 mL olmuştur ' + c('shyu') + '. '
  'Orbita kenarı boyunca işaretlenen landmarklardan bir ön yüzey oluşturan yöntemde iki gözlemcinin kurduğu ön yüzeylerle kesilen hacimler arasındaki uyum çok yüksek bulunmuştur ' + c('jansen') + '. '
  'Bu çalışmada da ön sınır, orbita kenarı konturundan kurulan bir yüzeyle tanımlanmıştır. '
  'Kuru kafatasında yazılımla ölçülen hacmin su yer değiştirme yöntemiyle ölçülen hacimle uyumlu olduğu deneysel bir çalışmada gösterilmiştir ' + c('deveci') + '. '
  'Otomatik segmentasyonun güvenilir ve tekrarlanabilir olmakla birlikte elle segmentasyonla uyumunun zayıf olduğu ' + c('kormi') + ', derin öğrenmeyle yapılan kemik orbita segmentasyonunun elle segmentasyonla yüksek uyum gösterdiği de bildirilmiştir ' + c('hamwood') + '.')
H3('Kenar Kalınlığının Ölçümü')
P('Klinik bilgisayarlı tomografinin kortikal kalınlığı ölçme yeteneği, özellikle günümüz tarayıcılarının nokta yayılım fonksiyonu içinde kalan milimetre altı aralıkta sınırlıdır ' + c('treece10') + '. '
  'Sabit eşik ve %50 göreli eşik gibi basit yöntemler, yapı görüntüleme sisteminin nokta yayılım fonksiyonuna göre ince olduğunda güvenilir değildir; yarı maksimum yöntemi 3 mm’nin altındaki kalınlıkları fazla tahmin etmektedir ' + c('treece10') + '. '
  'Çok ince kortekslerde yarı maksimum yöntemiyle ölçülen kalınlığın aslında görüntüleme bulanıklığının genişliği olduğu da gösterilmiştir ' + c('treece15') + '. '
  'Bu çalışmada kenar kalınlığı, yüzey normali boyunca ilerleyen ışınlarla tüm olgularda aynı yöntemle ölçülmüştür. Bu nedenle değerler mutlak kemik kalınlığı olarak değil, aynı yöntemle ölçülen bireyler arasında karşılaştırılabilir göreli büyüklükler olarak yorumlanmış; kalınlık ölçümleri çıkarıldığında da sonuçların değişmediği duyarlılık analiziyle gösterilmiştir.')
'''
EK['GEN_YUK'] = r'''
H3('Orbital Genişlik, Yükseklik ve Derinlik')
P(f'Bu çalışmada orbital genişlik (mf–ek) erkeklerde {v(mE_("OW_ort"),2)} mm, kadınlarda {v(mK_("OW_ort"),2)} mm; orbital yükseklik erkeklerde {v(mE_("OH_ort"),2)} mm, kadınlarda {v(mK_("OH_ort"),2)} mm bulunmuştur (iki taraf ortalaması). '
  f'Genişlikteki cinsiyet farkı (Cohen d sol {v(H1.loc["OW_sol","cohen_d"],2)}) yükseklikteki farktan (sol {v(H1.loc["OH_sol","cohen_d"],2)}) belirgin olarak büyüktür.')
P('Orbital genişliğin erkeklerde büyük olduğu Türk popülasyonunda tutarlı olarak gösterilmiştir. Konya’da genişlik ve yükseklik her iki tarafta erkeklerde anlamlı olarak büyük bulunmuş ' + c('pirinc') + ', Adana’da transvers çap erkeklerde 41,34 ± 2,32 mm, kadınlarda 39,34 ± 1,44 mm olarak ölçülmüştür ' + c('erdem23') + '. '
  'Bursa’daki çalışmada sağ orbital genişlik erkeklerde 40,95 ± 1,74 mm, kadınlarda 39,00 ± 1,61 mm; sağ orbital yükseklik erkeklerde 34,77 ± 2,13 mm, kadınlarda 33,85 ± 1,90 mm bulunmuştur ' + c('kocaman') + '. '
  'Konya’da 100 hastada yapılan başka bir çalışmada da tüm doğrusal ölçümler erkeklerde büyük bulunmuştur ' + c('acar19') + '. '
  'Diğer popülasyonlarda da genişlik çoğunlukla erkeklerde büyüktür ' + c('botwe', 'packir', 'kresic') + '; ancak Yunanistan’da 92 kuru kafatasında sol orbital genişlik kadınlarda büyük bulunmuş ' + c('triant') + ', Kosova’da ise genişlik ve yükseklik cinsiyete göre farklı bulunmamıştır ' + c('scendoni') + '.')
P('Mutlak değerler çalışmalar arasında ölçüm tanımına bağlı olarak farklılık göstermektedir. Konya’daki çalışmada genişlik ve yükseklik iki boyutlu koronal ve aksiyel kesitlerde ölçülmüş ' + c('pirinc') + ', bu çalışmada ise üç boyutlu landmarklar arasındaki uzaklık olarak hesaplanmıştır. '
  'Bu nedenle çalışmalar arasında yalnızca aynı tanımla yapılan ölçümler sayısal olarak karşılaştırılmış, diğerlerinde farkın yönü değerlendirilmiştir.')
P(f'Orbital derinlik bu çalışmada erkeklerde {v(mE_("derinlik_ort"),2)} mm, kadınlarda {v(mK_("derinlik_ort"),2)} mm bulunmuş ve erkeklerde anlamlı olarak büyüktür. '
  'Konya’da derinlik yalnız sol tarafta erkeklerde anlamlı olarak büyük bulunmuş ' + c('pirinc') + ', Ukrayna örnekleminde ise derinlik erkeklerde her iki tarafta büyük bulunmuştur ' + c('kontio') + '. '
  'Aynı çalışmada orbital hacimdeki cinsiyet farkının derinlikle açıklandığı, derinlik modele alındığında cinsiyetin hacim üzerinde anlamlı bir yordayıcı olmadığı gösterilmiştir ' + c('kontio') + '.')
'''
EK['APERTUR_MESAFE'] = r'''
H3('Apertür Alanı ve Çevresi')
P(f'Bu çalışmada apertür çevresi erkeklerde {v(mE_("APcevre_ort"),2)} mm, kadınlarda {v(mK_("APcevre_ort"),2)} mm; apertür alanı erkeklerde {v(mE_("APalan_ort"),0)} mm², kadınlarda {v(mK_("APalan_ort"),0)} mm² bulunmuştur. '
  f'Apertür çevresinin tek değişkenli doğruluğu (sol %{v(U.loc["APcevre_sol","LOO_toplam"])}) apertür alanınınkinden (sol %{v(U.loc["APalan_sol","LOO_toplam"])}) yüksektir. '
  'Adana’da orbita çevresi erkeklerde 127,81 mm, kadınlarda 124,73 mm ' + c('erdem23') + ', Bursa’da sağ orbita çevresi erkeklerde 128,93 mm, kadınlarda 123,82 mm bulunmuştur ' + c('kocaman') + '. '
  'Konya’da apertür alanı erkeklerde sağda 1055,26 ± 117,82 mm², kadınlarda 994,74 ± 144,17 mm² ' + c('pirinc') + ', başka bir Konya çalışmasında erkeklerde 1258 ± 67 mm², kadınlarda 1205 ± 66 mm² olarak ölçülmüştür ' + c('acar19') + '. '
  'Bu çalışmada alan, orbita kenarı konturunun Newell yöntemiyle hesaplanan düzlemsel alanıdır; alanın ölçüm yöntemi farklı olduğunda mutlak değerler karşılaştırılamaz.')
H3('İnterorbital ve Biorbital Mesafeler')
P(f'Bu çalışmada biorbital genişlik (ek–ek) erkeklerde {v(mE_("BOW_ek"),2)} mm, kadınlarda {v(mK_("BOW_ek"),2)} mm; interorbital mesafe (mf–mf) erkeklerde {v(mE_("IOD_mf"),2)} mm, kadınlarda {v(mK_("IOD_mf"),2)} mm bulunmuştur. '
  f'Biorbital genişliğin cinsiyet farkı (Cohen d {v(H1.loc["BOW_ek","cohen_d"],2)}) interorbital mesafeninkinden (d {v(H1.loc["IOD_mf","cohen_d"],2)}) belirgin olarak büyüktür.')
P('Türk popülasyonunda 200 erişkinde biorbital genişlik erkeklerde 95,18 ± 3,84 mm, kadınlarda 91,45 ± 3,78 mm, interorbital genişlik erkeklerde 20,67 ± 2,23 mm, kadınlarda 20,05 ± 2,67 mm bulunmuş; interorbital genişlikteki fark sınırda anlamlı kalmıştır (p=0,047) ' + c('dursun') + '. '
  'Adana’da da ekstraorbital mesafe erkeklerde 96,15, kadınlarda 92,44 mm, interorbital mesafe erkeklerde 20,14, kadınlarda 19,22 mm olarak bildirilmiştir ' + c('erdem23') + '. '
  'Biorbital genişliğin interorbital mesafeye göre daha güçlü bir cinsiyet ayırıcısı olması bu çalışmalarla uyumludur. Meta-analizde de biorbital genişlik, havuzlanmış doğruluğu hesaplanabilen iki parametreden biri olmuş ve %68,14 doğruluk vermiştir ' + c('newman') + '.')
'''
EK['MODELLER'] = r'''
H2('TEK VE ÇOK DEĞİŞKENLİ MODELLERİN DEĞERLENDİRİLMESİ')
P(f'Bu çalışmada 48 parametrenin {int((U.LOO_toplam >= 70).sum())} tanesi tek başına %70 ve üzerinde doğruluk vermiş, en iyi tek parametre olan sol orbital hacmin doğruluğu çok değişkenli fonksiyonun doğruluğundan {v(bl.dogru_LOO - U.loc["hacimK_sol","LOO_toplam"])} puan düşük kalmıştır. '
  'Çok değişkenli modellerin tek değişkenli ölçümlerden daha yüksek doğruluk verdiği meta-analizde de belirtilmiştir ' + c('newman') + '. '
  'Hırvatistan’da tek değişkenli doğruluk %53,43–71,88, çok değişkenli doğruluk %73,45 ' + c('kresic') + '; Suudi Arabistan’da tek değişkenli doğruluk %70–83,8, çok değişkenli doğruluk %92,1 bulunmuştur ' + c('packir') + '. '
  'Mısır’da orbital yüksekliğin de yer aldığı altı kraniyal ölçümle %80 doğruluk elde edilmiş ' + c('adel') + ', Ürdün’de ise çok değişkenli model %58,8’de kalmıştır ' + c('mustafa') + '.')
P('Bildirilen doğrulukların karşılaştırılmasında doğrulamanın nasıl yapıldığı önemlidir. Türkiye’de yedi kraniyal ölçümle %86 doğruluk bildiren çalışmada çapraz doğrulama ya da ayrı bir sınama kümesi tanımlanmamıştır ' + c('dursun') + '; Bursa’daki lojistik regresyon modelinde de çapraz doğrulama bildirilmemiştir ' + c('kocaman') + '. '
  'Romanya’daki çalışmada ise leave-one-out çapraz doğrulaması kullanılmıştır ' + c('scarlat') + '. '
  f'Bu çalışmada yeniden yerine koyma doğruluğu (%{v(bl.dogru_resub)}) ile leave-one-out doğruluğu (%{v(bl.dogru_LOO)}) arasındaki fark yalnızca {v(bl.dogru_resub - bl.dogru_LOO)} puandır.')
P('Son yıllarda orbita ölçümleriyle cinsiyet tahmininde makine öğrenmesi yöntemleri de kullanılmaktadır. Yunanistan’da 92 kuru kafatasında rastgele orman sınıflandırıcısıyla sınama kümesinde %68 doğruluk ve 0,72 eğri altında kalan alan bildirilmiş ' + c('triant') + ', Türkiye’de orbita yapılarının değişkenleriyle makine öğrenmesi algoritmaları sınanmıştır ' + c('taskin') + '. '
  'Tayland’da orbita, mastoid çıkıntı ve foramen magnumun birlikte değerlendirildiği yapay zekâ tabanlı nesne tanıma modelinde bağımsız sınama kümesinde %95,05 doğruluk bildirilmiş; aynı çalışmada geleneksel morfometrik analizin doğruluğu %34,11 olarak verilmiştir ' + c('phant') + '. '
  'Kafatasından cinsiyet tahmini yöntemlerini inceleyen kapsam derlemesinde diskriminant analizi ve lojistik regresyon istatistiksel öğrenme yöntemleri arasında yer almaktadır ' + c('wang24') + '. '
  f'Bu çalışmada tahmin, yorumlanabilir katsayılara sahip diskriminant analizi ve lojistik regresyonla yapılmış ve çapraz doğrulamada %{v(bl.dogru_LOO)}–{v(br.dogru_LOO)} doğruluk elde edilmiştir.')
'''
EK['BICIM_EK'] = r'''
P('Orbita biçiminin cinsiyet tahminindeki değerine ilişkin karşıt bulgular da bulunmaktadır. Hamann-Todd koleksiyonunda orbita apertürü üzerinde yapılan çalışmada ölçüm farklarının gözlemci içi hatadan küçük olduğu, geometrik morfometrik analizde biçim varyasyonunun yalnızca küçük bir yüzdesinin grup farklarına bağlı olduğu bulunmuş ve bu tekniklerin cinsiyet tahmininde kullanılmaması önerilmiştir ' + c('husmann') + '. '
  f'Bu çalışmada da cinsiyet biçim varyansının yalnızca %{v(H4.R2_cinsiyet*100)} kadarını açıklamıştır; ancak bu küçük pay, 393 bireyde permütasyon testiyle güçlü biçimde anlamlı bulunmuş ve biçim skorlarıyla %{v(H4.LDA_PC10_LOO)} doğruluk elde edilmiştir.')
P('Büyüklüğün orbital cinsiyet farkındaki payı hacim çalışmalarında da görülmektedir. Fransa’da 75 bireyde sağ, sol ve toplam orbital hacmin kafatası centroid büyüklüğüne oranlandığında da erkeklerde anlamlı olarak büyük kaldığı gösterilmiş ' + c('graillon') + ', Tayvan örnekleminde orbital hacmin boyla güçlü bir ilişki gösterdiği bildirilmiştir (r=0,718) ' + c('tseng') + '. '
  'Ukrayna örnekleminde ise hacimdeki cinsiyet farkının orbital derinlikle açıklandığı bulunmuştur ' + c('kontio') + '. '
  f'Bu çalışmada da Öklid uzaklık matrisi analizinde ham mesafelerin {ed_ham}/66’sı, büyüklüğe oranlanmış mesafelerin ise {ed_oran}/66’sı cinsiyete göre farklıdır; bu bulgu ham mesafelerdeki cinsiyet farkının yaklaşık yarısının genel büyüklükle açıklandığını göstermektedir.')
'''
EK['ASIM_EK'] = r'''
P('Orbita simetrisi klinik açıdan da önemlidir. Orbital hacimdeki 1 cm³’lük artışın ortalama 1 mm enoftalmusa yol açtığı ve 2 cm³’lük artışın klinik olarak anlamlı kabul edildiği belirtilmiştir ' + c('jansen') + '. '
  'Sağlam orbitalarda kemik orbita hacminin simetrisi İngiltere’de 100 erişkinde incelenmiş ' + c('walker22') + ', Şili’de 199 hastanın 398 orbitasında sağ ve sol hacim arasında fark bulunmamıştır (p=0,73) ' + c('andrades') + '. '
  'Segmentasyon yöntemlerinin aynı hastanın iki orbitası arasındaki hacim farkını aynı doğrulukla değerlendirdiği, ancak mutlak hacimlerde aynı doğruluğun sağlanamadığı bildirilmiştir ' + c('sigron') + '. '
  f'Bu çalışmada hacim asimetri indeksinin cinsiyete göre farklı olmaması ve tek başına ayırıcı değerinin bulunmaması (leave-one-out doğruluğu %{v(U.loc["AI_hacim","LOO_toplam"])}), iki orbita arasındaki hacim farkının her iki cinsiyette benzer olduğunu göstermektedir.')
P('İzmir’de 315 bireyde orbito-zigomatik bölgede yaşa ve cinsiyete bağlı değişiklikler ile asimetri incelenmiş ve ölçümlerin çoğu tüm yaş gruplarında erkeklerde büyük bulunmuştur ' + c('erdogan') + '. '
  'Bu çalışmada yönlü asimetri en çok frontomalare orbitale, dacryon ve orbitale noktalarında belirgin bulunmuştur; bu noktalar sırasıyla orbitanın lateral, medial ve inferior kenarında yer almaktadır.')
'''
EK['YAS_EK'] = r'''
P('Yaşın orbita ölçümleri üzerindeki etkisi diğer popülasyonlarda da gösterilmiştir. İstanbul’da 150 erişkinde kemik orbita hacmi tüm yaş gruplarında erkeklerde büyük bulunmuş, yaşın hacim üzerindeki doğrudan etkisi ise yalnızca kadınlarda anlamlı olmuştur ' + c('otu') + '. '
  'Ürdün’de minimum frontal genişlik, orbital yükseklik ve orbital indekste yaşla ilişkili değişiklikler bildirilmiş ' + c('mustafa') + ', İzmir’de interorbital mesafenin yaşla zayıf negatif ilişki gösterdiği bulunmuştur (r=−0,11) ' + c('erdogan') + '. '
  'Türk erişkinlerde interorbital genişliğin yaş gruplarına göre anlamlı farklılık gösteren tek parametre olduğu ' + c('dursun') + ', Hindistan’da orbital hacmin 40 yaşın altı ve üstü arasında anlamlı olarak farklı olduğu bildirilmiştir ' + c('sarkar') + '. '
  'Çin popülasyonunda kemik orbitanın yaşlanması otomatik segmentasyonla ayrıca incelenmiştir ' + c('pan') + '. '
  f'Bu çalışmada hacmin yaşla ilişkisi kadınlarda (r={v(YK.loc["hacimK_sol","r_K"],2)}) erkeklerden (r={v(YK.loc["hacimK_sol","r_E"],2)}) güçlüdür; bu bulgu yaşın hacim üzerindeki etkisinin kadınlarda belirgin olduğunu bildiren çalışmayla uyumludur ' + c('otu') + '.')
'''
EK['ADLI_EK'] = r'''
P('Bilinmeyen iskelet kalıntılarında cinsiyet tahmini, adli antropolojik incelemenin temel basamaklarından biridir ' + c('berg') + '. '
  'Kitlesel afetlerde adli antropolojinin kimliklendirmedeki rolü ' + c('deboer', 'hanson') + ' ve uluslararası kimliklendirme uygulamaları ' + c('interpol') + ' ayrıca tanımlanmıştır. '
  'Türkiye’de afetzede kimliklendirmesinde kullanılan yöntemler ve ülkedeki durum ' + c('akinci') + ', Türkiye Afet Müdahale Planı kapsamında afetzede kimliklendirmesinin adli bilimler açısından değerlendirilmesi ' + c('varol') + ' ve 6 Şubat 2023 Kahramanmaraş merkezli depremlerde Malatya’daki ölümler ' + c('oruc') + ' incelenmiştir. '
  'Bu bağlamda Türk popülasyonuna özgü, güncel ve bilgisayarlı tomografiyle uygulanabilir cinsiyet tahmini standartları, hem parçalı kalıntılarda hem de ölüm sonrası bilgisayarlı tomografinin kullanıldığı olgularda uygulama değeri taşımaktadır.')
P('Başka popülasyonlardan alınan denklemlerin uygulanmasında cinsiyete göre yönlü yanlılık sık görülmektedir; İtalyan örnekleminde Walker denklemleri erkeklerde %90–96, kadınlarda ise yalnızca %56–78 doğruluk vermiştir ' + c('cappella') + '. '
  f'Bu çalışmanın fonksiyonunda erkek (%{v(bl.duyarlilik)}) ve kadın (%{v(bl.ozgulluk)}) doğrulukları arasındaki fark {v(abs(bl.duyarlilik-bl.ozgulluk))} puanla sınırlı kalmıştır; yani fonksiyon iki cinsiyeti dengeli olarak sınıflamaktadır.')
'''
EK['DIGER_ALAN'] = r'''
H2('BULGULARIN DİĞER ALANLARA YANSIMASI')
P('Orbita boyutlarına ilişkin popülasyona ve cinsiyete özgü veriler adli yüz yaklaştırma çalışmalarında da kullanılmaktadır. Güney Afrikalı erişkinlerde göz ve orbita boyutları ile gözün orbita kenarına göre konumu yüz yaklaştırması için incelenmiş ' + c('vdw') + ', bilgisayarlı tomografiyle göz küresinin konumu ve kraniyofasiyal kimliklendirme için tahmin modelleri geliştirilmiştir ' + c('humphrey') + '. '
  'Bu çalışmanın Türk erişkinlere ait orbita genişliği, yüksekliği ve hacmi değerleri bu tür yaklaştırma çalışmaları için referans olarak kullanılabilir.')
P('Orbita hacmi ve simetrisi orbita cerrahisinde de önemlidir. Blow-out kırıklarının rekonstrüksiyon endikasyonları radyolojik ölçütlerle değerlendirilmekte ' + c('hashem') + ', kırıklarda hacimsel değerlendirme otomatik segmentasyonla yapılmaktadır ' + c('kormi') + '. '
  'Endokrin orbitopatide orbita ölçümleri üç boyutlu sefalometriyle incelenmiş ve erkeklerde orbita boyutlarının anlamlı olarak büyük olduğu gösterilmiştir ' + c('hierl') + '. '
  'Çinli erişkinlerde orbita yumuşak doku hacimleri de üç boyutlu bilgisayarlı tomografi rekonstrüksiyonuyla ölçülmüştür ' + c('du') + '. '
  'Bu çalışmada sağlıklı Türk erişkinlerde cinsiyete göre verilen orbital hacim ve asimetri değerleri, bu klinik değerlendirmelerde normal referans olarak kullanılabilir.')

H2('ÇALIŞMANIN GÜÇLÜ YÖNLERİ VE ÖZGÜN KATKISI')
P('Bu çalışmanın başlıca güçlü yönleri şunlardır. Birincisi, örneklem 393 bireyle Türk popülasyonundaki orbita çalışmalarının büyükleri arasındadır ve cinsiyet dağılımı dengelidir (196 erkek, 197 kadın). '
  'İkincisi, tüm olgular aynı tarayıcı protokolü, aynı kesit kalınlığı ve aynı rekonstrüksiyon kerneliyle incelenmiş, tüm ölçümler tek bir araştırmacı tarafından aynı yazılımda elle yapılmıştır. '
  'Üçüncüsü, her analizden önce yöntem, değişkenler ve karar ölçütleri yazılı olarak kayda geçirilmiş, sonuçlar görüldükten sonra analiz değiştirilmemiştir. '
  'Dördüncüsü, tüm doğruluk değerleri leave-one-out çapraz doğrulamasıyla hesaplanmış ve yeniden yerine koyma doğruluğuyla birlikte raporlanmıştır.')
P('Çalışmanın özgün katkıları şunlardır: Türk popülasyonunda orbita hacmi, kenar kalınlığı, apertür alanı ve çevresi, asimetri indeksleri ve 12 landmarklı geometrik morfometri aynı bireylerde bir arada değerlendirilmiştir; erişilebilen literatürde bu değerlendirmeleri bir arada yapan bir Türk çalışmasına rastlanmamıştır. '
  'Orbita biçimindeki cinsiyet farkı Procrustes analizi ve Öklid uzaklık matrisi analiziyle landmark düzeyinde gösterilmiş, farkın medial orbita kenarında yoğunlaştığı bulunmuştur. '
  'Yayımlanmış ölçütlerin Türk örneklemine aktarılabilirliği aynı bireylerde doğrudan sınanmış ve popülasyona özgü standart gereği sayısal olarak gösterilmiştir. '
  'Ayrıca fonksiyonun yaş gruplarında ve standart dışı noktalar çıkarıldığında da aynı doğruluğu koruduğu gösterilmiştir.')

H2('GELECEK ÇALIŞMALAR İÇİN ÖNERİLER')
P('Bu çalışmanın fonksiyonlarının Türkiye’nin farklı bölgelerinden, farklı merkezlerden ve farklı tarayıcılarla elde edilen bağımsız örneklemlerde sınanması gerekmektedir; Hırvatistan’da aynı ülkenin iki bölgesi arasında bile orbita ölçümlerinde fark bulunmuştur ' + c('kresic') + '. '
  'Ölçümlerin farklı gözlemciler tarafından yinelenerek gözlemciler arası uyumun belirlenmesi, yöntemin başka merkezlere aktarılmasını kolaylaştıracaktır; landmark tabanlı verilerde operatörler arası yanlılığın etkisi literatürde gösterilmiştir ' + c('daboul') + '. '
  'Orbitanın kafatasının daha ayırt edici bölgeleriyle birlikte kullanıldığı modellerin geliştirilmesi önerilir; tüm kafatasıyla elde edilen doğruluk yalnız orbitayla elde edilenden yüksektir ' + c('small', 'franklin') + '. '
  'Ölüm sonrası bilgisayarlı tomografi görüntülerinde ve parçalı kalıntılarda fonksiyonun uygulanabilirliğinin sınanması, 18–24 yaş grubunda daha geniş örneklemlerle değerlendirme yapılması ve kenar kalınlığının yüksek çözünürlüklü yöntemlerle doğrulanması da önerilmektedir.')
'''
