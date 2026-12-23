"""Tartışma bölümü (5). Sayılar kilitli çıktılardan okunur; her bilgi cümlesi kaynaklıdır.
Kaynak numaraları: tezin kaynakçasındaki mevcut numaralar sabit; yeni kaynaklar 163'ten başlayarak ilk geçiş sırasıyla.
Çıktı: tartisma.json -> bulgular_docx.js ; KAYNAK_EKLERI_TARTISMA.md"""
import json, re, os, numpy as np, pandas as pd
B = os.path.dirname(os.path.abspath(__file__)) + '/'
def v(x, d=1): return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
K = []
def Hd(x, l=2): K.append({'t': 'h', 'x': x, 'l': l})
def P(x): K.append({'t': 'p', 'x': x})
def TB(k, baslik, bas, sat, not_=None, oran=None): K.append({'t': 'tablo', 'k': k, 'baslik': baslik, 'bas': bas, 'sat': sat, 'not': not_, 'oran': oran})
def SK(k, dosya, alt, gen=15.5): K.append({'t': 'sekil', 'k': k, 'dosya': dosya, 'alt': alt, 'gen': gen})

# --- kaynaklar ---------------------------------------------------------------
MEVCUT = {'spradley': 13, 'daubert': 16, 'christensen': 18, 'ajanovic': 24, 'erdem25': 27, 'meral': 29, 'erdem23': 51, 'kocaman': 52,
          'ugradar': 56, 'mendelson': 58, 'ekizoglu': 75, 'murail': 76, 'klingenberg16': 80, 'kresic': 90, 'scendoni': 93, 'botwe': 94,
          'stull': 112, 'klingenberg15': 126, 'lele': 151, 'klmc': 152, 'klbm': 153}
YENI = {  # 163-165 Bulgular'da adla anılanlar (ilk geçiş Bulgular 4.11)
 'ji': 'Ji Y, Qian Z, Dong Y, Zhou H, Fan X. Quantitative morphometry of the orbit in Chinese adults based on a three-dimensional reconstruction method. J Anat. 2010;217(5):501-6. doi:10.1111/j.1469-7580.2010.01286.x',
 'du': 'Du Y, Lu BY, Chen J, He JF. Measurement of the orbital soft tissue volume in Chinese adults based on three-dimensional CT reconstruction. J Ophthalmol. 2019;2019:9721085. doi:10.1155/2019/9721085',
 'vdw': 'Van der Walt S, Oettlé AC. Dimensions and position of the eye for facial approximations in a South African cone beam computed tomography sample. J Forensic Sci. 2025;70(2):446-59. doi:10.1111/1556-4029.15693',
 'newman': 'Newman NI, Gurgel ML, da Silva-Filho JE, Moreira MJ, Carvalho FSR, Anderson KG, et al. Orbital morphometry on computed tomography for sex estimation: a systematic review and meta-analysis. Morphologie. 2026;111(372):101250. doi:10.1016/j.morpho.2026.101250',
 'small': 'Small C, Schepartz L, Hemingway J, Brits D. Three-dimensionally derived interlandmark distances for sex estimation in intact and fragmentary crania. Forensic Sci Int. 2018;287:127-35. doi:10.1016/j.forsciint.2018.02.012',
 'franklin': 'Franklin D, Cardini A, Flavel A, Kuliukas A. Estimation of sex from cranial measurements in a Western Australian population. Forensic Sci Int. 2013;229(1-3):158.e1-8. doi:10.1016/j.forsciint.2013.03.005',
 'scarlat': 'Scarlat MS, Curca GC. Three-dimensional analysis of orbital sexual dimorphism in a Romanian sample: implications for sex estimation and forensic facial reconstruction. Cureus. 2026;18(10):e117618. doi:10.7759/cureus.117618',
 'kaplanoglu': 'Kaplanoglu V, Kaplanoglu H, Toprak U, Parlak IS, Tatar IG, Deveer M, et al. Anthropometric measurements of the orbita and gender prediction with three-dimensional computed tomography images. Folia Morphol (Warsz). 2014;73(2):149-52. doi:10.5603/FM.2014.0022',
 'kaya': 'Kaya A, Uygun S, Eraslan C, Akar GC, Kocak A, Aktas E, et al. Sex estimation: 3D CTA-scan based on orbital measurements in Turkish population. Rom J Leg Med. 2014;22(4):257-62. doi:10.4323/rjlm.2014.257',
 'balaban': 'Balaban Djurević R, Drakul M, Mališ V, Šolaja T, Kozić L, Tanasković Dubravac M, et al. Anthropometric characteristics of the orbit assessed by multislice computed tomography in individuals without orbital pathology. Biomed Istraz. 2026;17(S1):1-11. doi:10.59137/BII202601635B',
 'swift': 'Swift L, Obertova Z, Franklin D. Demonstrating the empirical effect of population specificity of anthropological standards in a contemporary Australian population. Int J Legal Med. 2024;138(2):537-45. doi:10.1007/s00414-023-03031-z',
 'koterova': 'Kotěrová A, Velemínská J, Dupej J, Brzobohatá H, Pilný A, Brůžek J. Disregarding population specificity: its influence on the sex assessment methods from the tibia. Int J Legal Med. 2017;131(1):251-61. doi:10.1007/s00414-016-1413-5',
 'xing': 'Xing S, Gibbon VE, Clarke R, Liu W. Geometric morphometric analyses of orbit shape in Asian, African, and European human populations. Anthropol Sci. 2013;121(1):1-11.',
 'asb132': 'AAFS Academy Standards Board. ANSI/ASB Standard 132: standard for population affinity estimation in forensic anthropology. 1st ed. Colorado Springs (CO): American Academy of Forensic Sciences; 2023.',
 'ross': 'Ross AH, Williams SE. Ancestry studies in forensic anthropology: back on the frontier of racism. Biology (Basel). 2021;10(7):602. doi:10.3390/biology10070602',
 'toneva': 'Toneva D, Nikolova S, Tasheva-Terzieva E, Zlatareva D, Lazarov N. A geometric morphometric study on sexual dimorphism in viscerocranium. Biology (Basel). 2022;11(9):1333. doi:10.3390/biology11091333',
 'kahn': 'Kahn DM, Shaw RB Jr. Aging of the bony orbit: a three-dimensional computed tomographic study. Aesthet Surg J. 2008;28(3):258-64. doi:10.1016/j.asj.2008.02.007',
 'shaw': 'Shaw RB Jr, Katzel EB, Koltz PF, Yaremchuk MJ, Girotto JA, Kahn DM, et al. Aging of the facial skeleton: aesthetic implications and rejuvenation strategies. Plast Reconstr Surg. 2011;127(1):374-83. doi:10.1097/PRS.0b013e3181f95b2d',
 'jerkovic': 'Jerković I, Bašić Ž, Bareša T, Krešić E, Adamić Hadžić A, Dolić K, et al. The repeatability of standard cranial measurements on dry bones and MSCT images. J Forensic Sci. 2022;67(5):1938-47. doi:10.1111/1556-4029.15100',
 'williams': 'Williams BA, Rogers TL. Evaluating the accuracy and precision of cranial morphological traits for sex determination. J Forensic Sci. 2006;51(4):729-35. doi:10.1111/j.1556-4029.2006.00177.x',
 'lesciotto': 'Lesciotto KM, Klales AR. Using posterior probability informed thresholds to develop best practice recommendations for MorphoPASSE using the innominate, cranial, and combined traits. J Forensic Sci. 2026;71(1):182-96. doi:10.1111/1556-4029.70192',
 'bartholdy': 'Bartholdy BP, Sandoval E, Hoogland MLP, Schrader SA. Getting rid of dichotomous sex estimations: why logistic regression should be preferred over discriminant function analysis. J Forensic Sci. 2020;65(5):1685-91. doi:10.1111/1556-4029.14482',
 'rani': 'Rani D, Krishan K, Kanchan T. A methodological comparison of discriminant function analysis and binary logistic regression for estimating sex in forensic research and case-work. Med Sci Law. 2023;63(3):227-36. doi:10.1177/00258024221136687',
}
NO = {'ji': 163, 'du': 164, 'vdw': 165}
def c(*ks):
    out = []
    for k in ks:
        if k in MEVCUT: out.append(MEVCUT[k])
        else:
            if k not in NO: NO[k] = max(NO.values()) + 1
            out.append(NO[k])
    out = sorted(set(out)); s = []; i = 0
    while i < len(out):
        j = i
        while j + 1 < len(out) and out[j + 1] == out[j] + 1: j += 1
        s.append(f'{out[i]}–{out[j]}' if j - i >= 2 else ','.join(map(str, out[i:j + 1]))); i = j + 1
    return '(' + ','.join(s) + ')'

# --- veriler -----------------------------------------------------------------
U = pd.read_csv(B + 'tez_tek_degiskenli_48.csv').set_index('degisken')
BM = pd.read_csv(B + 'tez_cok_degiskenli_basarim.csv', index_col=0); bl, br = BM.loc['LDA'], BM.loc['LR']
H1 = pd.read_csv(B + 'tez_H1_cinsiyet_karsilastirma.csv').set_index('degisken')
H4 = pd.read_csv(B + 'tez_H4_bicim.csv').iloc[0]
AS = pd.read_csv(B + 'tez_bicim_asimetri.csv').iloc[0]
LM = pd.read_csv(B + 'tez_bicim_landmark_fark.csv').set_index('nokta')
ED = pd.read_csv(B + 'tez_bicim_edma.csv')
YK = pd.read_csv(B + 'tez_yas_korelasyon.csv').set_index('degisken')
YA = pd.read_csv(B + 'tez_yasgrubu_anova.csv'); YD = pd.read_csv(B + 'tez_yasgrubu_dfa.csv')
PR = pd.read_csv(B + 'tez_populasyon_karsilastirma.csv'); PT = PR[PR.uyum != 'uyumsuz']
LK = pd.read_csv(B + 'literatur_kesim_dogrulugu_393.csv'); LK = LK[~LK.kaynak.str.startswith('Scendoni')]
BTU = pd.read_csv(B + 'tez_populasyon_bt_uygulama.csv')
D0 = pd.read_csv(B + 'tez_duyarlilik_0CM.csv')
lit_all = pd.concat([LK.toplam, BTU.toplam])
nE70 = int((LK.erkek_dedigi > 70).sum() + (BTU.erkek_dedigi > 70).sum()); nK70 = int((LK.erkek_dedigi < 30).sum() + (BTU.erkek_dedigi < 30).sum())
ed_ham = int((ED.q < 0.05).sum()); ed_oran = int((ED.oran_q < 0.05).sum())
medial = LM.loc[['d-r', 'd-l', 'mf-r', 'mf-l'], 'yuzde_toplam'].sum()
s2 = D0.iloc[4]; ana = D0.iloc[0]
pq = int((PT.q < 0.05).sum()); pn = len(PT)
ji_iod = PT[(PT.kaynak.str.startswith('Ji')) & (PT.olcum.str.startswith('İnterorbital'))]
tr_er = PT[PT.kaynak.str.startswith('Erdem')]
H0 = pd.read_csv('/home/claude/results/Ham_veri_400_denek.csv', encoding='utf-8-sig'); K0 = pd.read_csv(B + 'kohort393_43parametre.csv'); H0 = H0[H0.denek.isin(K0.denek)]
H0['E'] = H0.cinsiyet.str.strip().str[0].str.upper() == 'E'
hE, hK = H0[H0.E].hacimK_ort.mean(), H0[~H0.E].hacimK_ort.mean()
md = open(B + 'tez_H2_cok_degiskenli.md', encoding='utf-8').read()
kat = dict((a_, float(b_)) for a_, b_ in re.findall(r'(\w+) (-?[\d.]+)', re.search(r'Ham katsayılar: (.*?); sabit', md).group(1)))
sab = float(re.search(r'sabit (-?[\d.]+)', md).group(1)); cE, cK = map(float, re.search(r'E (-?[\d.]+), K (-?[\d.]+)', md).groups()); kes = (cE + cK) / 2
def Dx(row): return sum(kat[k_] * row[k_] for k_ in kat) + sab
def post(Dv): return 1 / (1 + np.exp(-(cE - cK) * (Dv - kes)))
mE = H0[H0.E][list(kat)].mean().round(2); mK = H0[~H0.E][list(kat)].mean().round(2)
YDi = YD.set_index('grup')
ADD = {'hacimK_sol': 'sol orbital hacim, cm³', 'OW_sol': 'sol orbital genişlik, mm', 'kal_sup_sol': 'sol superior kenar kalınlığı, mm', 'kal_inf_sol': 'sol inferior kenar kalınlığı, mm', 'APalan_sol': 'sol apertür alanı, mm²', 'OH_sag': 'sağ orbital yükseklik, mm'}

# --- metin -------------------------------------------------------------------
Hd('5. TARTIŞMA', 1)
Hd('5.1. ORBİTANIN CİNSİYET TAHMİNİNDEKİ YERİ VE BU ÇALIŞMANIN DOĞRULUĞU')
P(f'Bu çalışmada 393 erişkin Türk bireyin bilgisayarlı tomografi görüntülerinde orbitadan elde edilen ölçümlerle cinsiyet, aşamalı diskriminant fonksiyonuyla %{v(bl.dogru_LOO)}, ikili lojistik regresyonla %{v(br.dogru_LOO)} doğrulukla tahmin edilmiştir. '
  f'Bu değerler leave-one-out çapraz doğrulamasıyla elde edilmiş olup modellerin eğri altında kalan alanları {v(bl.AUC,3)} ve {v(br.AUC,3)}’dir.')
P('Bilgisayarlı tomografi tabanlı orbita morfometrisini inceleyen sistematik derleme ve meta-analizde 11 çalışma değerlendirilmiş, tek tek çalışmalarda doğruluk %50,00 ile %83,77 arasında bulunmuştur; tek değişkenli havuzlanmış doğruluk biorbital genişlik için %68,14, orbital yükseklik için %64,02 olarak hesaplanmış ve yazarlar yöntemin cinsiyet tahmininde tamamlayıcı bir araç olarak kullanılmasını önermiştir ' + c('newman') + '. '
  'Bu çalışmada aynı iki parametrenin tek değişkenli doğruluğu biorbital genişlik (ek–ek) için ' + f'%{v(U.loc["BOW_ek","LOO_toplam"])}, orbital yükseklik (iki taraf ortalaması) için %{v(U.loc["OH_ort","LOO_toplam"])} bulunmuş ve meta-analizin havuzlanmış değerleriyle uyumlu kalmıştır. '
  'Meta-analizde de çok değişkenli modellerin tek değişkenli ölçümlerden daha yüksek doğruluk verdiği bildirilmiştir ' + c('newman') + '.')
P('Hırvat popülasyonunda 414 çok kesitli bilgisayarlı tomografi üzerinde 12 landmark ve sekiz ölçümle yapılan çalışmada tek değişkenli fonksiyonların doğruluğu %53,43–71,88, çok değişkenli fonksiyonun doğruluğu %73,45 bulunmuştur ' + c('kresic') + '. '
  'Romanya’da 163 bilgisayarlı tomografide 10 landmarkla yapılan çalışmada en iyi tek ölçüm biorbital genişlik (%73,0) olmuş, çok değişkenli doğrusal model %69,9’da kalmış, biçim ve centroid büyüklüğünün birlikte kullanıldığı model ise %76,7 doğruluğa ulaşmıştır ' + c('scarlat') + '. '
  f'Bu çalışmanın çok değişkenli doğruluğu her iki çalışmanınkinden yüksektir. Duyarlılık analizinde orbital hacim aday değişkenlerden çıkarıldığında doğruluğun %{v(ana.LOO)}’dan %{v(s2.LOO)}’a düşmesi, bu farkın önemli bir bölümünün orbital hacimden kaynaklandığını göstermektedir; '
  'adı geçen iki çalışmada orbital hacim ölçülmemiştir ' + c('kresic', 'scarlat') + '.')
P('Orbitanın tek başına kafatasının en ayırt edici bölgesi olmadığı bilinmektedir. Güney Afrikalı 227 kafatasında bölgesel landmarklar arası mesafelerle yapılan çalışmada çapraz doğrulanmış doğruluk orbitalarda %71,8, nazomaksiller bölgede %83,7 ve tüm kafatasında %88,2 bulunmuştur ' + c('small') + '. '
  'Batı Avustralya’da 400 bilgisayarlı tomografide tüm kafatası ölçümleriyle %90’a varan doğruluk elde edilmiş ' + c('franklin') + ', Türk popülasyonunda 400 bireyde dört kraniyal parametreyle kurulan lojistik regresyon modeli kadınların %87,5’ini, erkeklerin %87,0’ını doğru sınıflamıştır ' + c('ekizoglu') + '. '
  'Kraniyal modellerin doğruluğunun %90’ı aşmadığı, postkraniyal modellerin ise %94’e ulaştığı gösterilmiştir ' + c('spradley') + '. '
  'Bu çalışmanın %81 düzeyindeki doğruluğu, yalnız orbitayla yapılan çalışmaların üst sınırında, tüm kafatasını kullanan yöntemlerin ise altında yer almaktadır. Orbita bu nedenle tek başına kesin bir cinsiyet göstergesi olarak değil, kafatasının diğer bölgeleri bulunmadığında ya da parçalı kalıntılarda kullanılabilecek tamamlayıcı bir bölge olarak değerlendirilmelidir ' + c('newman', 'small') + '.')

Hd('5.2. TÜRK POPÜLASYONUNDAKİ ÇALIŞMALARLA KARŞILAŞTIRMA')
P('Türk popülasyonunda orbita ölçümleriyle yapılan cinsiyet tahmini çalışmaları doğrusal ölçümler ve diskriminant ya da lojistik regresyon analizleriyle sınırlı kalmıştır. '
  '21–50 yaş arası 600 Türk erişkinin bilgisayarlı tomografisinde orbital genişlik, orbital yükseklik, biorbital ve interoküler genişlik ölçülerek diskriminant analiziyle %73 doğruluk elde edilmiş ve yazarlar orbita ölçümlerinin adli değerini sınırlı bulmuştur ' + c('meral') + '. '
  '13–86 yaş arası 112 bireyin üç boyutlu bilgisayarlı tomografi anjiyografisinde en iyi tek değişken erkekler için sol orbital genişlik (%71,7), kadınlar için sol orbital yükseklik (%69,2) olmuş; sol genişlik ve yüksekliğin birlikte kullanıldığı model erkeklerde %80,0, kadınlarda %69,2 doğruluk vermiştir ' + c('kaya') + '. '
  'Bursa’da 414 bireyde 3D Slicer ile yapılan çalışmada aşamalı lojistik regresyonla %78,3 doğruluk bildirilmiştir ' + c('kocaman') + '. '
  f'Bu çalışmanın %{v(bl.dogru_LOO)}–{v(br.dogru_LOO)} düzeyindeki doğruluğu, Türk popülasyonunda yalnız orbita ölçümleriyle bildirilen değerlerin üzerindedir.')
P('Türk çalışmalarındaki bulgular cinsiyet farkının yönü ve büyüklüğü bakımından tümüyle tutarlı değildir. '
  'Adana’da 126 bireyde 3D Slicer ile oluşturulan modellerde orbitanın transvers çapı erkeklerde büyük bulunurken vertikal çap cinsiyete göre farklı bulunmamış ' + c('erdem23') + '; 240 bireyde yapılan başka bir çalışmada orbital genişlik erkeklerde, orbital yükseklik ise kadınlarda büyük bulunmuştur ' + c('erdem25') + '. '
  'Ankara’da 280 bireyde ise hem orbital genişlik hem de orbital yükseklik erkeklerde büyük bulunmuştur ' + c('kaplanoglu') + '. '
  f'Bu çalışmada orbital yükseklik erkeklerde anlamlı olarak büyük bulunmuş, ancak etki büyüklüğü (Cohen d sağda {v(H1.loc["OH_sag","cohen_d"],2)}, solda {v(H1.loc["OH_sol","cohen_d"],2)}) orbital genişliğe (sol {v(H1.loc["OW_sol","cohen_d"],2)}) ve orbital hacme (sol {v(H1.loc["hacimK_sol","cohen_d"],2)}) göre küçük kalmıştır. '
  'Orbital yüksekliğin cinsiyet ayrımındaki zayıflığı meta-analizde ' + c('newman') + ', Batı Avustralya örnekleminde ' + c('franklin') + ' ve Bosna-Hersek’te 77 bireyde yapılan bilgisayarlı tomografi çalışmasında da gösterilmiştir ' + c('balaban') + '. '
  'Çalışmalar arasındaki bu farklılıklar, yükseklik ölçümünün uç noktalarının tanımındaki farklılıkla ilişkili olabilir; orbital bölge ölçümlerinin tekrarlanabilirliğinin düşük olduğu ve tanımlarının netleştirilmesi gerektiği bildirilmiştir ' + c('jerkovic', 'stull') + '.')
P('Türk örnekleminde orbita biçiminin Procrustes temelli geometrik morfometri ya da Öklid uzaklık matrisi analiziyle cinsiyete göre incelendiği bir çalışmaya rastlanmamıştır. '
  'Bu çalışma, Türk popülasyonunda orbita ölçümlerini hacim, kenar kalınlığı ve asimetri indeksleriyle birlikte, aynı bireylerde landmark temelli biçim analiziyle bir arada değerlendirmektedir.')

Hd('5.3. ORBİTAL HACİM')
P(f'Bu çalışmada cinsiyetler arasındaki en büyük fark orbital hacimde bulunmuş (Cohen d sağda {v(H1.loc["hacimK_sag","cohen_d"],2)}, solda {v(H1.loc["hacimK_sol","cohen_d"],2)}) ve tek değişkenli analizde en yüksek doğruluk sol orbital hacimle elde edilmiştir (%{v(U.loc["hacimK_sol","LOO_toplam"])}). '
  f'İki tarafın ortalaması erkeklerde {v(hE,2)} cm³, kadınlarda {v(hK,2)} cm³ olup aradaki fark {v(hE-hK,2)} cm³’tür.')
P('Erkek orbital hacminin kadınlardan büyük olduğu farklı popülasyonlarda tutarlı olarak gösterilmiştir. Ukrayna’dan 174 erişkinde otomatik segmentasyonla ölçülen hacim erkeklerde sağda 29,02, solda 28,95 mL, kadınlarda 25,48 ve 25,39 mL bulunmuş ve erkek orbitaları ortalama %14 daha büyük bildirilmiştir (21). '
  'Tayvan’da 94 erişkinde konik ışınlı bilgisayarlı tomografiyle ölçülen hacim erkeklerde 25,67 ± 1,89 cm³, kadınlarda 22,21 ± 1,23 cm³ olarak bulunmuştur (31); İngiltere’de 100 erişkinde ise ortalama hacim erkeklerde 24,8 cm³, kadınlarda 21,6 cm³ olup fark 3,2 cm³’tür (53). '
  'İsviçre’de 186 hastada iki orbitanın toplam hacmi kadınlarda 54 mL, erkeklerde 62 mL bulunmuştur (100). '
  'Hacmin yaşla arttığını gösteren çalışmada da hacim her iki yaş grubunda erkeklerde anlamlı olarak büyüktür (56). '
  'Buna karşılık Hindistan’da 49 bireyde konik ışınlı bilgisayarlı tomografiyle yapılan çalışmada hacimde cinsiyet farkı bulunmamıştır (97).')
P(f'Bu çalışmada bulunan {v(hE-hK,2)} cm³’lük cinsiyet farkı bu çalışmalardaki 3–4 cm³’lük farklarla uyumludur (21,31,53). Mutlak hacim değerleri ise çalışmalar arasında farklıdır; '
  'orbital hacim ölçümünde kullanılan araç ve yöntemlerin çalışmalar arasında farklılık gösterdiği (45) ve elle, yarı otomatik ve otomatik segmentasyon yöntemleriyle elde edilen hacimlerin birbirinden farklı olabildiği bildirilmiştir (119). '
  'Bu nedenle başka çalışmalarda bildirilen mutlak hacim değerleri kesim noktası olarak kullanılmamalı; hacme dayalı cinsiyet tahmini aynı ön sınır tanımı ve aynı segmentasyon yöntemiyle elde edilen değerlerle yapılmalıdır. '
  f'Bu çalışmada hacmin ön sınırı orbita kenarı konturundan kurulan yüzeyle tanımlanmış ve bu yüzeyin 1 mm önünde kalan vokseller çıkarılmıştır (bkz. 3.6); kırpılmamış hacimle elde edilen doğruluğun (%{v(U.loc["hacim_sol","LOO_toplam"])}) kırpılmış hacimle aynı düzeyde olması, sonucun bu tanıma bağlı olmadığını göstermektedir.')

Hd('5.4. KENAR KALINLIĞI VE ORBİTAL İNDEKS')
P(f'Bu çalışmada superior kenar kalınlığı kadınlarda erkeklerden büyük bulunmuştur (Cohen d sağda {v(H1.loc["kal_sup_sag","cohen_d"],2)}, solda {v(H1.loc["kal_sup_sol","cohen_d"],2)}); inferior, medial ve lateral kenar kalınlıklarında ise anlamlı cinsiyet farkı bulunmamıştır. '
  'Kraniyal cinsiyet tahmininde görsel olarak değerlendirilen beş özellikten biri orbita kenarıdır (67). '
  'Ancak bu çalışmada ölçülen kalınlık, kenarın görsel olarak değerlendirilen biçimini değil, ışın izleme yöntemiyle yüzey normali boyunca ölçülen kemik kalınlığını ifade etmektedir (bkz. 3.7.3); bu nedenle iki bulgu doğrudan karşılaştırılamaz. '
  'Bilgisayarlı tomografide milimetre altı kalınlıkların tarayıcının nokta yayılım fonksiyonu nedeniyle olduğundan büyük ölçüldüğü bilinmektedir (22,124); bu çalışmadaki kalınlık değerleri bu nedenle mutlak kemik kalınlığı olarak değil, aynı yöntemle ölçülen bireyler arasında karşılaştırılabilir göreli değerler olarak yorumlanmalıdır. '
  'Orbita kenar kalınlığını bilgisayarlı tomografiyle cinsiyete göre ölçen karşılaştırılabilir bir çalışma bulunamamıştır. '
  'Superior kenar kalınlığı aşamalı diskriminant fonksiyonuna orbital hacim ve genişlikten sonra giren üçüncü değişken olmuş ve fonksiyona bağımsız bir katkı yapmıştır.')
P(f'Orbital indeks kadınlarda erkeklerden büyük bulunmuştur (Cohen d sağda {v(H1.loc["OI_sag","cohen_d"],2)}, solda {v(H1.loc["OI_sol","cohen_d"],2)}); yani kadın orbitaları genişliklerine göre görece daha yüksektir. '
  'Ganalı 350 bireyde orbital indeks kadınlarda büyük bulunmuş (94), 240 Türk erişkinde de orbital yükseklik kadınlarda büyük bulunmuştur (27). '
  'Bu çalışmada orbital genişlikteki cinsiyet farkının yükseklikteki farktan belirgin olarak büyük olması, indeksin kadınlarda yüksek çıkmasını açıklamaktadır.')

Hd('5.5. DİĞER POPÜLASYONLARLA KARŞILAŞTIRMA')
P('Orbita boyutlarının ve biçiminin popülasyonlar arasında farklılık gösterdiği bilinmektedir. Asya, Afrika ve Avrupa örneklemlerinde orbita konturunun geometrik morfometriyle karşılaştırıldığı çalışmada bölgesel biçim farkları saptanmış; Asya örnekleminde orbita konturu uzun ve yuvarlak, Avrupa örnekleminde kareye yakın ve eğimli, Afrika örnekleminde ise daha kısa bulunmuştur ' + c('xing') + '. '
  'Bu çalışmada popülasyonlar, adli antropolojide güncel standartların önerdiği biçimde coğrafi köken ve popülasyon yakınlığı kavramıyla adlandırılmıştır ' + c('asb132') + '; soy kavramının sosyal ırkın yerine kullanılmasının eleştirildiği dikkate alınarak tarihsel ırk sınıflamaları kullanılmamıştır ' + c('ross') + '.')
P(f'Bu çalışmanın ölçüm tanımıyla uyumlu ya da kısmen uyumlu ölçüm bildiren bilgisayarlı tomografi çalışmalarıyla yapılan {pn} karşılaştırmanın {pq} tanesinde Türk örneklemiyle kaynak örneklem arasında Benjamini–Hochberg düzeltmesi sonrası anlamlı fark bulunmuştur ({{T:pop}}, {{S:orman}}). '
  'Karşılaştırmada kullanılan çalışmalar Adana’dan Türk erişkinler ' + c('erdem23') + ', 64 Çinli erişkin ' + c('ji') + ', 103 Çinli erişkin ' + c('du') + ', 350 Ganalı birey ' + c('botwe') + ' ve konik ışınlı bilgisayarlı tomografiyle incelenen 197 Güney Afrikalı erişkindir ' + c('vdw') + '.')
P(f'Türk örnekleminin orbital genişliği ve yüksekliği Çin örneklemine göre belirgin olarak büyük bulunmuştur. Buna karşılık interorbital mesafe (mf–mf) Türk örnekleminde erkeklerde {v(ji_iod[ji_iod.cinsiyet=="E"].tr_ort.iloc[0])} mm, kadınlarda {v(ji_iod[ji_iod.cinsiyet=="K"].tr_ort.iloc[0])} mm iken Çin örnekleminde sırasıyla {v(ji_iod[ji_iod.cinsiyet=="E"].lit_ort.iloc[0])} ve {v(ji_iod[ji_iod.cinsiyet=="K"].lit_ort.iloc[0])} mm bildirilmiştir ' + c('ji') + '; '
  f'bu fark karşılaştırmaların en büyüğüdür (Hedges g {v(ji_iod.g.min(),2)} ile {v(ji_iod.g.max(),2)}). Biorbital genişlikte ise iki örneklem arasında anlamlı fark bulunmamıştır. '
  'Güney Afrika örneklemlerinde d–ek orbital genişliği Türk örnekleminden büyük, orbital indeks ise küçüktür ' + c('vdw') + '; yani Türk orbitaları Güney Afrika örneklemlerine göre daha dar, orbital indeks bakımından ise daha yüksektir.')
P(f'Aynı ülkeden bildirilen değerlerle de anlamlı farklar bulunmuştur: Adana örneklemiyle yapılan {len(tr_er)} karşılaştırmanın {int((tr_er.q<0.05).sum())} tanesinde fark anlamlıdır ' + c('erdem23') + '. '
  'Hırvatistan’ın iki bölgesi arasında da dört orbita ölçümünün anlamlı olarak farklı bulunması ' + c('kresic') + ', popülasyon içi bölgesel farkların ve ölçüm yöntemindeki farklılıkların aynı ülkeden elde edilen standartları bile etkileyebileceğini göstermektedir. '
  'Bu nedenle {T:pop}’deki farklar yalnız popülasyon farkı olarak değil, landmark tanımı, görüntüleme yöntemi ve örneklem yaş yapısındaki farklılıkların birlikte etkisi olarak yorumlanmalıdır.')

Hd('5.6. YAYIMLANMIŞ ÖLÇÜTLERİN BAŞKA POPÜLASYONA AKTARILMASI')
P(f'Türk ve diğer popülasyonlarda yayımlanmış {len(lit_all)} kesim noktası ve diskriminant fonksiyonu bu çalışmanın örneklemine uygulandığında doğruluk %{v(lit_all.min())}–{v(lit_all.max())} arasında kalmış ve hiçbiri bu örneklemde kurulan çok değişkenli fonksiyonun doğruluğuna ulaşmamıştır. '
  f'Bu ölçütlerin {nE70} tanesinde bireylerin %70’inden fazlası erkek, {nK70} tanesinde %70’inden fazlası kadın olarak sınıflanmıştır. ')
P('Başka popülasyonlardan türetilen standartların uygulandığı çalışmalar benzer sonuçlar bildirmiştir. Güncel Avustralya örnekleminde 771 bilgisayarlı tomografide beş kraniyal yöntemin 35 modeli sınandığında doğruluk ortalama %21,2 azalmış, ortalama cinsiyet yanlılığı %29,6’ya ulaşmış ve kadınlar aşırı oranda yanlış sınıflanmıştır ' + c('swift') + '. '
  'Batı Avustralya’da da yabancı standartlar uygulandığında kadınların sıklıkla yanlış sınıflandığı bildirilmiştir ' + c('franklin') + '. '
  'Çek örneklemine başka popülasyonların tibia fonksiyonları uygulandığında doğruluk %53,6–69,7’ye düşmüş ve yazarlar bunu büyük olasılıkla seküler değişime bağlamıştır ' + c('koterova') + '. '
  'Bu çalışmanın bulguları, orbita ölçümleriyle cinsiyet tahmininde de popülasyona özgü ve güncel standartların gerekli olduğunu göstermektedir. Başka bir popülasyondan alınan bir kesim noktasının uygulanması, sınıflamayı kaynak örneklemin ortalamasının bu örneklemin ortalamasından küçük ya da büyük olmasına göre tek bir cinsiyete kaydırmaktadır.')

Hd('5.7. BİÇİM VE BÜYÜKLÜK')
P(f'Geometrik morfometrik analizde kadın ve erkek ortalama orbita biçimleri arasındaki fark anlamlı bulunmuş (Procrustes uzaklığı {v(H4.procrustes_uzakligi,4)}, Goodall F {v(H4.Goodall_F,2)}, permütasyon p<0,001), ancak cinsiyet biçim varyansının yalnız %{v(H4.R2_cinsiyet*100)}’ini açıklamıştır. '
  f'Öklid uzaklık matrisi analizinde 66 landmark mesafesinin {ed_ham} tanesi ham değer olarak cinsiyete göre farklıyken, mesafeler centroid büyüklüğüne oranlandığında bu sayı {ed_oran}’ye inmiştir. '
  'Bu bulgu, orbital cinsiyet farkının büyük bölümünün büyüklükten, daha küçük bir bölümünün biçimden kaynaklandığını göstermektedir.')
P('340 bireyin (156 erkek, 184 kadın) bilgisayarlı tomografisinde 31 landmarkla viserokranyumu inceleyen çalışmada büyüklüğün biçimden daha iyi bir cinsiyet ayırıcısı olduğu sonucuna varılmış; yalnız biçime dayalı en yüksek doğruluk ise orbital bölgede elde edilmiştir ' + c('toneva') + '. '
  'Bosna popülasyonunda 211 kafatasının üç boyutlu modelinde 12 orbital landmarkla yapılan çalışmada biçim ve büyüklüğün birlikte kullanıldığı diskriminant analizi erkeklerde %86,33, kadınlarda %88,89 doğruluk vermiş; büyüklük etkisi çıkarıldığında doğruluk erkeklerde %82,01, kadınlarda %80,55’e düşmüş ve orbita büyüklüğünün biçimdeki cinsiyet farkını anlamlı olarak etkilediği gösterilmiştir ' + c('ajanovic') + '. '
  'Romanya örnekleminde de allometri düzeltmesinin biçime dayalı doğruluğu %71,2’den %74,2’ye çıkardığı bildirilmiştir ' + c('scarlat') + '. '
  f'Bu çalışmada biçim varyansının %{v(H4.allometri_R2*100)}’i centroid büyüklüğüyle açıklanmış, büyüklük modelde tutulduğunda da cinsiyetin biçim üzerindeki etkisi anlamlı kalmıştır (permütasyon p<0,001); ilk on temel bileşen skoruyla kurulan diskriminant fonksiyonunun doğruluğu %{v(H4.LDA_PC10_LOO)} olmuştur. Biçim ve büyüklük arasındaki bu ilişki, allometrinin geometrik morfometrideki kavramsal çerçevesiyle uyumludur ' + c('klingenberg16') + '.')
P(f'Landmark düzeyindeki analizde cinsiyet farkı medial orbita kenarındaki noktalarda yoğunlaşmış; dakriyon ve maksillofrontale noktaları iki tarafta birlikte toplam farkın %{v(medial)}’ini oluşturmuş, orbitale noktasında ise iki tarafta da anlamlı fark bulunmamıştır. '
  'Literatürde orbita cinsiyet farkının landmark düzeyinde hangi bölgede yoğunlaştığını gösteren karşılaştırılabilir bir veri bulunamamıştır. '
  'İnterorbital mesafenin erkeklerde büyük olduğunu gösteren çalışmalar ' + c('erdem23', 'kaplanoglu', 'balaban') + ' bu bulguyla aynı yöndedir.')

Hd('5.8. ASİMETRİ')
P(f'Bu çalışmada orbita biçiminde anlamlı yönlü asimetri bulunmuş (yönlü asimetri büyüklüğü {v(AS.yonlu_asimetri,4)}, permütasyon p<0,001) ve bireysel asimetri erkeklerde kadınlardan büyük bulunmuştur (p={v(AS.p_cins,3)}). '
  'Geometrik morfometride yönlü asimetri bütün bireylerde aynı tarafa doğru olan sistematik farkı, bireysel ya da dalgalı asimetri ise bireylerin bu ortalamadan sapmasını ifade eder ' + c('klmc', 'klbm', 'klingenberg15') + '.')
P('Orbitada taraf farkının yönü çalışmalar arasında tutarlı değildir. Ankara’da 280 bireyde sağ orbita soldan geniş bulunmuş ' + c('kaplanoglu') + ', Bosna-Hersek’te de sağ orbitanın daha geniş olduğu ve orbital hacmin simetrik olduğu bildirilmiştir ' + c('balaban') + '. '
  'Buna karşılık 240 Türk erişkinde her iki cinsiyette sol orbital ölçümler sağdan büyük bulunmuş ' + c('erdem25') + ', İzmir’de ise taraf farkı kadınlarda hem genişlikte hem yükseklikte, erkeklerde yalnız yükseklikte görülmüştür ' + c('kaya') + '. '
  'Bu çalışmanın yönlü asimetri bulgusu, orbitada taraf farkı bildiren çalışmalarla uyumludur; ancak asimetrinin yönünün popülasyona ve ölçüm yöntemine göre değiştiği görülmektedir. '
  'Erişkin insan orbitasında bireysel asimetrinin cinsiyete göre farkını inceleyen karşılaştırılabilir bir çalışma bulunamamıştır.')

Hd('5.9. YAŞIN ETKİSİ')
hk, kl = YK.loc['hacimK_sol'], (YK.loc['kal_lat_sol'] if 'kal_lat_sol' in YK.index else None)
P(f'Bu çalışmada orbital hacim yaşla zayıf ancak anlamlı bir pozitif ilişki göstermiştir (sol orbita r={v(hk.r,2)}). '
  'Üç boyutlu bilgisayarlı tomografi çalışmalarında orbital apertür genişliği ve alanının her iki cinsiyette yaşla arttığı, süperior kenarın medialde, inferior kenarın ise kadınlarda lateralde, erkeklerde tüm uzunluğu boyunca geri çekildiği gösterilmiştir ' + c('kahn') + '. '
  '120 bireyde yapılan bir başka çalışmada apertür genişlemesinin süperomedial ve inferolateral orbita kenarlarındaki değişikliklerle birlikte olduğu bildirilmiş ' + c('shaw') + ', yüz iskeletinde orbita kenarının süperomedial ve inferolateral bölümlerinin yaşla rezorpsiyona yatkın bölgeler olduğu belirtilmiştir ' + c('mendelson') + '. '
  'Orbital hacmin yaşla arttığı bilgisayarlı tomografiyle yapılan hacim çalışmasında da gösterilmiştir ' + c('ugradar') + '.')
P('Buna karşılık Ankara’da 280 bireyde orbita parametreleriyle yaş arasında ilişki bulunmamıştır ' + c('kaplanoglu') + '; bu çalışmada 2 mm kesit kalınlığı kullanılmış ve orbital hacim ölçülmemiştir. '
  '240 Türk erişkinde ise yaş arttıkça orbital oranların azaldığı bildirilmiştir ' + c('erdem25') + '. '
  f'Bu çalışmada lateral kenar kalınlığı yaşla orta düzeyde (sol r={v(YK.loc["kal_lat_sol","r"],2)}), superior kenar kalınlığı ise zayıf düzeyde (sol r={v(YK.loc["kal_sup_sol","r"],2)}) azalmıştır; orbita kenar kalınlığının yaşla değişimini doğrudan ölçen karşılaştırılabilir bir çalışma bulunamamıştır.')
P(f'18–24 yaş grubunda diskriminant fonksiyonunun doğruluğu kadınlarda %{v(YDi.loc["18–24","dogru_K"])}, erkeklerde %{v(YDi.loc["18–24","dogru_E"])} olmuştur; bu grupta erkeklerin bir bölümü kadın olarak sınıflanmıştır. '
  f'Ancak bu grup {int(YDi.loc["18–24","n"])} bireyle en küçük gruptur ve gruplar arasındaki doğruluk farkı anlamlı değildir. '
  'Bu yaş grubundaki erkek doğruluğunun daha geniş bir örneklemde ayrıca sınanması gerekir.')
P(f'Cinsiyet ile yaş grubu arasında hiçbir parametrede düzeltme sonrası anlamlı etkileşim bulunmamış ve diskriminant fonksiyonunun doğruluğu yaş gruplarında %{v(YD.dogru_top.min())}–{v(YD.dogru_top.max())} arasında kalmıştır. '
  'Bu bulgu, yaşla ilişkili değişikliklerin her iki cinsiyette görüldüğünü bildiren çalışmalarla uyumludur ' + c('kahn', 'shaw') + '; fonksiyonun doğruluğu 18–65 yaş aralığında yaş grubuna göre anlamlı farklılık göstermemiştir.')

Hd('5.10. STANDART TANIMLI NOKTALARLA DUYARLILIK')
P('Bu çalışmada kullanılan noktalardan superior kenar orta noktası ve orbita apeksi standart kraniyometri kılavuzlarında tanımlı değildir; kenar kalınlığı ölçümü de orbitaya özgü olarak doğrulanmamıştır. '
  f'Bu nedenle analizler, bu noktalardan türetilen ölçümler çıkarılarak, analizden önce belirlenen bir ölçütle yinelenmiştir. Bu ölçümler çıkarıldığında diskriminant fonksiyonunun doğruluğu %{v(D0.iloc[2].LOO)} olmuş ve ana modelle aynı kalmıştır; '
  'superior kenar orta noktası olmadan 10 standart noktayla yinelenen biçim analizinde de cinsiyet farkı anlamlı kalmıştır. '
  f'Orbital hacim de çıkarıldığında doğruluk %{v(s2.LOO)}’a düşmüştür. Bu bulgular, sonuçların standart dışı noktalara bağlı olmadığını, ayrımın önemli bölümünün ise orbital hacimden geldiğini göstermektedir. '
  'Standart kraniyometrik noktalar kullanılarak yapılan çalışmalarla karşılaştırma yapılırken bu model esas alınabilir.')

Hd('5.11. ADLİ UYGULAMA AÇISINDAN DEĞERLENDİRME')
P('Adli bilimlerde bir yöntemin bilinen ya da beklenen hata oranının belirlenmesi ve bildirilmesi, bilimsel kanıtın kabul edilebilirliğinde temel ölçütlerden biridir ' + c('daubert', 'christensen') + '. '
  'Kraniyal özelliklerin değerlendirildiği çalışmada gözlemci içi hatası %10 ve altında, doğruluğu %80 ve üzerinde olan özellikler yüksek nitelikli olarak tanımlanmıştır ' + c('williams') + '. '
  'Ancak Daubert kararının belirli bir asgari doğruluk oranı öngörmediği ve adli antropoloji yayınlarında bu kararın böyle bir eşik gerektiriyormuş gibi yorumlandığı vurgulanmıştır ' + c('lesciotto') + '. '
  f'Bu çalışmanın %{v(bl.dogru_LOO)} ve %{v(br.dogru_LOO)} doğrulukları bu metodolojik ölçütün üzerindedir; ancak bu değer yasal bir eşik olarak değil, yöntemin beklenen hata oranı olarak raporlanmalıdır.')
P('Posterior olasılığa dayalı eşiklerin kullanılması, kesim noktasına dayalı ikili sınıflamaya göre doğruluğu artırmaktadır; MorphoPASSE çalışmasında 0,85 ve 0,95 posterior olasılık eşikleri 0,50 eşiğine göre doğruluğu yükseltmiştir ' + c('lesciotto') + '. '
  'Olasılıklı yaklaşım, tahminin güvenilirliğinin her olgu için ayrı bildirilmesine de olanak tanır ' + c('murail') + '. '
  f'Bu çalışmada 0,95 eşiği uygulandığında diskriminant fonksiyonuyla bireylerin %{v(bl.kesin_oran)}’ine cinsiyet atanmış ve bu bireylerde doğruluk %{v(bl.kesin_dogru)} olmuştur; lojistik regresyonda bu değerler sırasıyla %{v(br.kesin_oran)} ve %{v(br.kesin_dogru)}’dir. '
  'Uygulamada orbita fonksiyonu, olasılığı 0,95’i aşan olgularda yüksek güvenle, diğer olgularda ise yalnızca diğer bulgularla birlikte değerlendirilecek bir destekleyici bulgu olarak kullanılabilir.')
P(f'Bu çalışmada lojistik regresyon ve diskriminant analizi neredeyse aynı doğruluğu vermiştir (fark {v(br.dogru_LOO-bl.dogru_LOO)} puan). '
  'Humerus ölçümlerinde iki yöntemin leave-one-out doğruluklarının çok yakın olduğu gösterilmiş, ancak lojistik regresyonun olasılık vermesi ve katı ikili sınıflamadan kaçınması nedeniyle tercih edilmesi önerilmiştir ' + c('bartholdy') + '. '
  '497 bireyde kulak ölçümleriyle yapılan çalışmada da iki yöntem eşdeğer bulunmuştur (%76,3 ve %76,2) ' + c('rani') + '. '
  f'Bu çalışmada Box M sınamasında kovaryans matrislerinin homojen olmaması diskriminant analizinin bir varsayımının karşılanmadığını göstermektedir; bu varsayımı gerektirmeyen lojistik regresyonun aynı doğruluğu vermesi (%{v(br.dogru_LOO)}) ve Hosmer–Lemeshow sınamasıyla veriye uyumlu bulunması, sonucun bu varsayıma bağlı olmadığını göstermektedir.')

P('Fonksiyonun bilinmeyen bir olguya uygulanması şu adımlarla yapılır. Önce olgunun bilgisayarlı tomografisinde bu çalışmadaki tanımlarla altı ölçüm alınır: sol orbital hacim, sol orbital genişlik, sol superior ve inferior kenar kalınlıkları, sol apertür alanı ve sağ orbital yükseklik. '
  'Ardından diskriminant skoru D = ' + ' + '.join(f'({v(kat[k_],4)} × {ADD[k_]})' for k_ in kat) + f' + ({v(sab,4)}) formülüyle hesaplanır ve kesim noktasıyla ({v(kes,3)}) karşılaştırılır; D bu değerden büyükse olgu erkek, küçükse kadın olarak sınıflanır. '
  f'Örneğin ölçümleri bu çalışmadaki erkek ortalamalarına eşit bir olguda D={v(Dx(mE),2)} ve erkek olma olasılığı {v(post(Dx(mE)),3)}, kadın ortalamalarına eşit bir olguda ise D={v(Dx(mK),2)} ve erkek olma olasılığı {v(post(Dx(mK)),3)}’tür. '
  'Ortalama değerlerdeki bir olguda bile olasılığın 0,95 eşiğine ulaşmaması, orbita fonksiyonunun tek başına kesin karar için değil, olasılığın bildirildiği destekleyici bir bulgu olarak kullanılması gerektiğini göstermektedir.')

Hd('5.12. HİPOTEZLERİN DEĞERLENDİRİLMESİ')
P(f'H₁ hipotezi (doğrusal ölçümler, hacim ve kenar kalınlığının cinsiyetler arasında farklılık gösterdiği) büyük ölçüde desteklenmiştir: karşılaştırılan {len(H1)} değişkenin {int((H1.p_BH<0.05).sum())} tanesinde Benjamini–Hochberg düzeltmesi sonrası anlamlı fark bulunmuştur. '
  'İnferior, medial ve lateral kenar kalınlıkları ile asimetri indekslerinin çoğunda fark bulunmamış; superior kenar kalınlığı ve orbital indeks ise kadınlarda büyük bulunmuştur.')
P(f'H₂ hipotezi (orbital parametrelerin birleşiminin cinsiyeti şans düzeyinin anlamlı olarak üzerinde doğrulukla sınıflandırdığı) desteklenmiştir: diskriminant fonksiyonu %{v(bl.dogru_LOO)}, lojistik regresyon %{v(br.dogru_LOO)} doğruluk vermiş ve her iki model şans düzeyinin anlamlı olarak üzerinde bulunmuştur.')
P(f'H₄ hipotezi (orbita biçiminin Procrustes uzayında cinsiyetler arasında farklılık gösterdiği) desteklenmiştir: ortalama biçimler arasındaki fark permütasyon testiyle anlamlı bulunmuş, büyüklük modelde tutulduğunda da anlamlı kalmış ve biçim skorlarıyla %{v(H4.LDA_PC10_LOO)} doğruluk elde edilmiştir.')

# --- tablo ve şekil -----------------------------------------------------------
yer_ad = {'Türkiye (Adana)': 'Türkiye', 'Çin': 'Çin', 'Gana': 'Gana', 'Güney Afrika (Siyah)': 'Güney Afrika, Sahra altı kökenli', 'Güney Afrika (Beyaz)': 'Güney Afrika, Avrupa kökenli'}
kno = {'Erdem': c('erdem23'), 'Ji ': c('ji'), 'J Oph': c('du'), 'Botwe': c('botwe'), 'Van der': c('vdw')}
def kn(k): return next(vv for kk, vv in kno.items() if k.startswith(kk))
rows = []
for r in PT.itertuples():
    rows.append([f'{yer_ad[r.ulke]} {kn(r.kaynak)}', r.olcum + (' †' if r.uyum == 'kısmen' else ''), 'E' if r.cinsiyet == 'E' else 'K',
                 f'{v(r.tr_ort,2)} ± {v(r.tr_ss,2)}', f'{v(r.lit_ort,2)} ± {v(r.lit_ss,2)} ({int(r.lit_n)})', v(r.g, 2), '<0,001' if r.q < 0.001 else v(r.q, 3)])
TB('pop', f'Bu çalışmanın ortalamalarının bilgisayarlı tomografi ile ölçüm yapan diğer çalışmalarla karşılaştırılması ({pn} karşılaştırma)',
   ['Kaynak popülasyon', 'Ölçüm', 'E/K', 'Bu çalışma ort ± SS', 'Kaynak ort ± SS (n)', 'Hedges g', 'q'], rows,
   'E: erkek, K: kadın. Hedges g: (bu çalışma − kaynak) / havuzlanmış SS; pozitif değer Türk örnekleminde büyük. q: Welch t testi p değerlerine Benjamini–Hochberg düzeltmesi. †: ölçüm tanımı kısmen uyumlu. '
   'Güney Afrika örneklemleri kaynakta konik ışınlı bilgisayarlı tomografiyle ölçülmüştür. Ölçüm tanımı uyumsuz olan ölçümler ve ölçümlerini tek bir iki boyutlu görüntüde yapan çalışmalar tabloya alınmamıştır.',
   oran=[2.6, 2.6, 0.8, 1.5, 1.7, 0.9, 0.9])
SK('orman', 'sekil_populasyon_orman.png', 'Bu çalışmanın ortalamaları ile diğer popülasyonlardan bildirilen ortalamalar arasındaki fark (Hedges g ve %95 güven aralığı). '
   'Pozitif değer Türk örnekleminde büyük, negatif değer kaynak örneklemde büyük. Mavi dolu daireler erkekleri, turuncu boş daireler kadınları gösterir; gri dikey çizgi farkın sıfır olduğu düzeydir. †: ölçüm tanımı kısmen uyumlu.')

_tb = [b for b in K if b['t'] in ('tablo', 'sekil')]; K = [b for b in K if b['t'] not in ('tablo', 'sekil')]
_i = next(i for i, b in enumerate(K) if b['t'] == 'h' and b['x'].startswith('5.6.')); K = K[:_i] + _tb + K[_i:]
# --- numaralama ---------------------------------------------------------------
tn, sn = {}, {}
for b in K:
    if b['t'] == 'tablo': tn[b['k']] = len(tn) + 1; b['baslik'] = f'Tablo 5.{tn[b["k"]]}. ' + b['baslik']
    if b['t'] == 'sekil': sn[b['k']] = len(sn) + 1; b['alt'] = f'Şekil 5.{sn[b["k"]]}. ' + b['alt']
EK_ = {0: 'da', 1: 'de', 2: 'de', 3: 'te', 4: 'te', 5: 'te', 6: 'da', 7: 'de', 8: 'de', 9: 'da'}
def yer(t):
    def sub(m):
        no = (tn if m.group(1) == 'T' else sn)[m.group(2)]
        return ('Tablo 5.' if m.group(1) == 'T' else 'Şekil 5.') + str(no) + ('’' + EK_[no % 10] if m.group(3) else '')
    return re.sub(r'\{([TS]):(\w+)\}(’(?:de|da|te|ta))?', sub, t)
for b in K:
    for f in ('x', 'baslik', 'alt', 'not'):
        if b.get(f): b[f] = yer(b[f])
json.dump(K, open(B + 'tartisma.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
with open(B + 'KAYNAK_EKLERI_TARTISMA.md', 'w', encoding='utf-8') as f:
    f.write('# Kaynakçaya eklenenler: 163 ve sonrası (Bulgular 4.11 ve Tartışma)\n\nİlk geçiş sırasıyla. 163–165 Bulgular 4.11’de adla anılır; numara Tez_Tam’da eklenecek.\n\n')
    for k, n in sorted(NO.items(), key=lambda t: t[1]): f.write(f'{n}. {YENI[k]}\n')
print(len(K), 'blok;', len(tn), 'tablo;', len(sn), 'şekil; yeni kaynak', len(NO), '(', min(NO.values()), '-', max(NO.values()), ')')
