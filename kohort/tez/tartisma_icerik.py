"""Tartışma bölümü (5). Sayılar kilitli çıktılardan okunur; her bilgi cümlesi kaynaklıdır.
Kaynak numaraları: tezin kaynakçasındaki mevcut numaralar sabit; yeni kaynaklar 163'ten başlayarak ilk geçiş sırasıyla.
Çıktı: tartisma.json -> bulgular_docx.js ; KAYNAK_EKLERI_TARTISMA.md"""
import json, re, os, numpy as np, pandas as pd
B = os.path.dirname(os.path.abspath(__file__)) + '/'
def v(x, d=1): return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
K = []
def Hd(x, l=2): K.append({'t': 'h', 'x': x, 'l': l})
_n = [0, 0]
def H2(x): _n[0] += 1; _n[1] = 0; Hd(f'5.{_n[0]}. {x}', 2)
def H3(x): _n[1] += 1; Hd(f'5.{_n[0]}.{_n[1]}. {x}', 3)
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

MEVCUT.update({'berg': 10, 'oruc': 4, 'interpol': 5, 'deboer': 14, 'cappella': 15, 'christensen_ab': 17, 'pirinc': 20, 'kontio': 21, 'treece10': 22, 'colman17': 25, 'dursun': 28, 'otu': 30, 'tseng': 31,
  'doube': 32, 'ceker': 34, 'akinci': 38, 'varol': 39, 'hanson': 41, 'sentucq': 45, 'jansen': 48, 'walker22': 53, 'deveci': 54, 'pan': 55, 'erdogan': 57, 'shearer': 59, 'daboul': 60,
  'wang24': 65, 'walker08': 67, 'dereli': 74, 'triant': 81, 'phant': 82, 'taskin': 83, 'can': 89, 'packir': 91, 'ozdik': 92, 'graillon': 95, 'husmann': 96, 'sarkar': 97, 'hierl': 98,
  'hashem': 99, 'acar19': 101, 'humphrey': 102, 'goldman07a': 103, 'christe': 104, 'goldman07b': 105, 'goldman08': 106, 'uldin': 107, 'friedli': 108, 'weber01': 110, 'carew': 111,
  'colman19': 113, 'fedorov': 114, 'rolfe': 115, 'shyu': 118, 'chepurnyi': 119, 'sigron': 100, 'kormi': 120, 'hamwood': 121, 'porto': 122, 'spoor': 124, 'treece15': 125, 'gillot': 137, 'hofmann': 146})
YENI.update({
 'adel': 'Adel R, Ahmed HM, Hassan OA, Abdelgawad EA. Assessment of craniometric sexual dimorphism using multidetector computed tomographic imaging in a sample of Egyptian population. Am J Forensic Med Pathol. 2019;40(1):19-26. doi:10.1097/PAF.0000000000000439',
 'mustafa': 'Mustafa A, Abusamra H, Kanaan N, Alsalem M, Allouh M, Kalbouneh H. Morphometric study of the facial skeleton in Jordanians: a computed tomography scan-based study. Forensic Sci Int. 2019;302:109916. doi:10.1016/j.forsciint.2019.109916',
 'andrades': 'Andrades P, Cuevas P, Hernández R, Danilla S, Villalobos R. Characterization of the orbital volume in normal population. J Craniomaxillofac Surg. 2018;46(4):594-9. doi:10.1016/j.jcms.2018.02.003'})
def mE_(c): return H0[H0.E][c].mean()
def mK_(c): return H0[~H0.E][c].mean()

# --- metin -------------------------------------------------------------------
Hd('5. TARTIŞMA', 1)
H2('ORBİTANIN CİNSİYET TAHMİNİNDEKİ YERİ VE BU ÇALIŞMANIN DOĞRULUĞU')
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
H2('PARAMETRELERİN LİTERATÜRLE KARŞILAŞTIRILMASI')
H3('Türk Popülasyonunda Yapılan Çalışmalar')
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
H3('Orbital Hacim')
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
H3('Kenar Kalınlığı ve Orbital İndeks')
P(f'Bu çalışmada superior kenar kalınlığı kadınlarda erkeklerden büyük bulunmuştur (Cohen d sağda {v(H1.loc["kal_sup_sag","cohen_d"],2)}, solda {v(H1.loc["kal_sup_sol","cohen_d"],2)}); inferior, medial ve lateral kenar kalınlıklarında ise anlamlı cinsiyet farkı bulunmamıştır. '
  'Kraniyal cinsiyet tahmininde görsel olarak değerlendirilen beş özellikten biri orbita kenarıdır (67). '
  'Ancak bu çalışmada ölçülen kalınlık, kenarın görsel olarak değerlendirilen biçimini değil, ışın izleme yöntemiyle yüzey normali boyunca ölçülen kemik kalınlığını ifade etmektedir (bkz. 3.7.3); bu nedenle iki bulgu doğrudan karşılaştırılamaz. '
  'Bilgisayarlı tomografide milimetre altı kalınlıkların tarayıcının nokta yayılım fonksiyonu nedeniyle olduğundan büyük ölçüldüğü bilinmektedir (22,124); bu çalışmadaki kalınlık değerleri bu nedenle mutlak kemik kalınlığı olarak değil, aynı yöntemle ölçülen bireyler arasında karşılaştırılabilir göreli değerler olarak yorumlanmalıdır. '
  'Orbita kenar kalınlığını bilgisayarlı tomografiyle cinsiyete göre ölçen karşılaştırılabilir bir çalışma bulunamamıştır. '
  'Superior kenar kalınlığı aşamalı diskriminant fonksiyonuna orbital hacim ve genişlikten sonra giren üçüncü değişken olmuş ve fonksiyona bağımsız bir katkı yapmıştır.')
P(f'Orbital indeks kadınlarda erkeklerden büyük bulunmuştur (Cohen d sağda {v(H1.loc["OI_sag","cohen_d"],2)}, solda {v(H1.loc["OI_sol","cohen_d"],2)}); yani kadın orbitaları genişliklerine göre görece daha yüksektir. '
  'Ganalı 350 bireyde orbital indeks kadınlarda büyük bulunmuş (94), 240 Türk erişkinde de orbital yükseklik kadınlarda büyük bulunmuştur (27). '
  'Bu çalışmada orbital genişlikteki cinsiyet farkının yükseklikteki farktan belirgin olarak büyük olması, indeksin kadınlarda yüksek çıkmasını açıklamaktadır.')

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
H2('DİĞER POPÜLASYONLARLA KARŞILAŞTIRMA')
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

H2('YAYIMLANMIŞ ÖLÇÜTLERİN BAŞKA POPÜLASYONA AKTARILMASI')
P(f'Türk ve diğer popülasyonlarda yayımlanmış {len(lit_all)} kesim noktası ve diskriminant fonksiyonu bu çalışmanın örneklemine uygulandığında doğruluk %{v(lit_all.min())}–{v(lit_all.max())} arasında kalmış ve hiçbiri bu örneklemde kurulan çok değişkenli fonksiyonun doğruluğuna ulaşmamıştır. '
  f'Bu ölçütlerin {nE70} tanesinde bireylerin %70’inden fazlası erkek, {nK70} tanesinde %70’inden fazlası kadın olarak sınıflanmıştır. ')
P('Başka popülasyonlardan türetilen standartların uygulandığı çalışmalar benzer sonuçlar bildirmiştir. Güncel Avustralya örnekleminde 771 bilgisayarlı tomografide beş kraniyal yöntemin 35 modeli sınandığında doğruluk ortalama %21,2 azalmış, ortalama cinsiyet yanlılığı %29,6’ya ulaşmış ve kadınlar aşırı oranda yanlış sınıflanmıştır ' + c('swift') + '. '
  'Batı Avustralya’da da yabancı standartlar uygulandığında kadınların sıklıkla yanlış sınıflandığı bildirilmiştir ' + c('franklin') + '. '
  'Çek örneklemine başka popülasyonların tibia fonksiyonları uygulandığında doğruluk %53,6–69,7’ye düşmüş ve yazarlar bunu büyük olasılıkla seküler değişime bağlamıştır ' + c('koterova') + '. '
  'Bu çalışmanın bulguları, orbita ölçümleriyle cinsiyet tahmininde de popülasyona özgü ve güncel standartların gerekli olduğunu göstermektedir. Başka bir popülasyondan alınan bir kesim noktasının uygulanması, sınıflamayı kaynak örneklemin ortalamasının bu örneklemin ortalamasından küçük ya da büyük olmasına göre tek bir cinsiyete kaydırmaktadır.')

H2('BİÇİM VE BÜYÜKLÜK')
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

P('Orbita biçiminin cinsiyet tahminindeki değerine ilişkin karşıt bulgular da bulunmaktadır. Hamann-Todd koleksiyonunda orbita apertürü üzerinde yapılan çalışmada ölçüm farklarının gözlemci içi hatadan küçük olduğu, geometrik morfometrik analizde biçim varyasyonunun yalnızca küçük bir yüzdesinin grup farklarına bağlı olduğu bulunmuş ve bu tekniklerin cinsiyet tahmininde kullanılmaması önerilmiştir ' + c('husmann') + '. '
  f'Bu çalışmada da cinsiyet biçim varyansının yalnızca %{v(H4.R2_cinsiyet*100)}’ini açıklamıştır; ancak bu küçük pay, 393 bireyde permütasyon testiyle güçlü biçimde anlamlı bulunmuş ve biçim skorlarıyla %{v(H4.LDA_PC10_LOO)} doğruluk elde edilmiştir.')
P('Büyüklüğün orbital cinsiyet farkındaki payı hacim çalışmalarında da görülmektedir. Fransa’da 75 bireyde sağ, sol ve toplam orbital hacmin kafatası centroid büyüklüğüne oranlandığında da erkeklerde anlamlı olarak büyük kaldığı gösterilmiş ' + c('graillon') + ', Tayvan örnekleminde orbital hacmin boyla güçlü bir ilişki gösterdiği bildirilmiştir (r=0,718) ' + c('tseng') + '. '
  'Ukrayna örnekleminde ise hacimdeki cinsiyet farkının orbital derinlikle açıklandığı bulunmuştur ' + c('kontio') + '. '
  f'Bu çalışmada da Öklid uzaklık matrisi analizinde ham mesafelerin {ed_ham}/66’sı, büyüklüğe oranlanmış mesafelerin ise {ed_oran}/66’sı cinsiyete göre farklıdır; bu bulgu orbital cinsiyet farkının büyük bölümünün genel büyüklükten kaynaklandığını desteklemektedir.')
H2('ASİMETRİ')
P(f'Bu çalışmada orbita biçiminde anlamlı yönlü asimetri bulunmuş (yönlü asimetri büyüklüğü {v(AS.yonlu_asimetri,4)}, permütasyon p<0,001) ve bireysel asimetri erkeklerde kadınlardan büyük bulunmuştur (p={v(AS.p_cins,3)}). '
  'Geometrik morfometride yönlü asimetri bütün bireylerde aynı tarafa doğru olan sistematik farkı, bireysel ya da dalgalı asimetri ise bireylerin bu ortalamadan sapmasını ifade eder ' + c('klmc', 'klbm', 'klingenberg15') + '.')
P('Orbitada taraf farkının yönü çalışmalar arasında tutarlı değildir. Ankara’da 280 bireyde sağ orbita soldan geniş bulunmuş ' + c('kaplanoglu') + ', Bosna-Hersek’te de sağ orbitanın daha geniş olduğu ve orbital hacmin simetrik olduğu bildirilmiştir ' + c('balaban') + '. '
  'Buna karşılık 240 Türk erişkinde her iki cinsiyette sol orbital ölçümler sağdan büyük bulunmuş ' + c('erdem25') + ', İzmir’de ise taraf farkı kadınlarda hem genişlikte hem yükseklikte, erkeklerde yalnız yükseklikte görülmüştür ' + c('kaya') + '. '
  'Bu çalışmanın yönlü asimetri bulgusu, orbitada taraf farkı bildiren çalışmalarla uyumludur; ancak asimetrinin yönünün popülasyona ve ölçüm yöntemine göre değiştiği görülmektedir. '
  'Erişkin insan orbitasında bireysel asimetrinin cinsiyete göre farkını inceleyen karşılaştırılabilir bir çalışma bulunamamıştır.')

P('Orbita simetrisi klinik açıdan da önemlidir. Orbital hacimdeki 1 cm³’lük artışın ortalama 1 mm enoftalmusa yol açtığı ve 2 cm³’lük artışın klinik olarak anlamlı kabul edildiği belirtilmiştir ' + c('jansen') + '. '
  'Sağlam orbitalarda kemik orbita hacminin simetrisi İngiltere’de 100 erişkinde incelenmiş ' + c('walker22') + ', Şili’de 199 hastanın 398 orbitasında sağ ve sol hacim arasında fark bulunmamıştır (p=0,73) ' + c('andrades') + '. '
  'Segmentasyon yöntemlerinin aynı hastanın iki orbitası arasındaki hacim farkını aynı doğrulukla değerlendirdiği, ancak mutlak hacimlerde aynı doğruluğun sağlanamadığı bildirilmiştir ' + c('sigron') + '. '
  f'Bu çalışmada hacim asimetri indeksinin cinsiyete göre farklı olmaması ve tek başına ayırıcı değerinin bulunmaması (leave-one-out doğruluğu %{v(U.loc["AI_hacim","LOO_toplam"])}), iki orbita arasındaki hacim farkının her iki cinsiyette benzer olduğunu göstermektedir.')
P('İzmir’de 315 bireyde orbito-zigomatik bölgede yaşa ve cinsiyete bağlı değişiklikler ile asimetri incelenmiş ve ölçümlerin çoğu tüm yaş gruplarında erkeklerde büyük bulunmuştur ' + c('erdogan') + '. '
  'Bu çalışmada yönlü asimetri en çok frontomalare orbitale, dakriyon ve orbitale noktalarında belirgin bulunmuştur; bu noktalar sırasıyla orbitanın lateral, medial ve inferior kenarında yer almaktadır.')
H2('YAŞIN ETKİSİ')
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

P('Yaşın orbita ölçümleri üzerindeki etkisi diğer popülasyonlarda da gösterilmiştir. İstanbul’da 150 erişkinde kemik orbita hacmi tüm yaş gruplarında erkeklerde büyük bulunmuş, yaşın hacim üzerindeki doğrudan etkisi ise yalnızca kadınlarda anlamlı olmuştur ' + c('otu') + '. '
  'Ürdün’de minimum frontal genişlik, orbital yükseklik ve orbital indekste yaşla ilişkili değişiklikler bildirilmiş ' + c('mustafa') + ', İzmir’de interorbital mesafenin yaşla zayıf negatif ilişki gösterdiği bulunmuştur (r=−0,11) ' + c('erdogan') + '. '
  'Türk erişkinlerde interorbital genişliğin yaş gruplarına göre anlamlı farklılık gösteren tek parametre olduğu ' + c('dursun') + ', Hindistan’da orbital hacmin 40 yaşın altı ve üstü arasında anlamlı olarak farklı olduğu bildirilmiştir ' + c('sarkar') + '. '
  'Çin popülasyonunda kemik orbitanın yaşlanması otomatik segmentasyonla ayrıca incelenmiştir ' + c('pan') + '. '
  f'Bu çalışmada hacmin yaşla ilişkisi kadınlarda (r={v(YK.loc["hacimK_sol","r_K"],2)}) erkeklerden (r={v(YK.loc["hacimK_sol","r_E"],2)}) güçlüdür; bu bulgu yaşın hacim üzerindeki etkisinin kadınlarda belirgin olduğunu bildiren çalışmayla uyumludur ' + c('otu') + '.')
H2('STANDART TANIMLI NOKTALARLA DUYARLILIK')
P('Bu çalışmada kullanılan noktalardan superior kenar orta noktası ve orbita apeksi standart kraniyometri kılavuzlarında tanımlı değildir; kenar kalınlığı ölçümü de orbitaya özgü olarak doğrulanmamıştır. '
  f'Bu nedenle analizler, bu noktalardan türetilen ölçümler çıkarılarak, analizden önce belirlenen bir ölçütle yinelenmiştir. Bu ölçümler çıkarıldığında diskriminant fonksiyonunun doğruluğu %{v(D0.iloc[2].LOO)} olmuş ve ana modelle aynı kalmıştır; '
  'superior kenar orta noktası olmadan 10 standart noktayla yinelenen biçim analizinde de cinsiyet farkı anlamlı kalmıştır. '
  f'Orbital hacim de çıkarıldığında doğruluk %{v(s2.LOO)}’a düşmüştür. Bu bulgular, sonuçların standart dışı noktalara bağlı olmadığını, ayrımın önemli bölümünün ise orbital hacimden geldiğini göstermektedir. '
  'Standart kraniyometrik noktalar kullanılarak yapılan çalışmalarla karşılaştırma yapılırken bu model esas alınabilir.')

H2('ADLİ UYGULAMA AÇISINDAN DEĞERLENDİRME')
P('Bilinmeyen iskelet kalıntılarında cinsiyet tahmini, adli antropolojik incelemenin temel basamaklarından biridir ' + c('berg') + '. '
  'Kitlesel afetlerde adli antropolojinin kimliklendirmedeki rolü ' + c('deboer', 'hanson') + ' ve uluslararası kimliklendirme uygulamaları ' + c('interpol') + ' ayrıca tanımlanmıştır. '
  'Türkiye’de afetzede kimliklendirmesinde kullanılan yöntemler ve ülkedeki durum ' + c('akinci') + ', Türkiye Afet Müdahale Planı kapsamında afetzede kimliklendirmesinin adli bilimler açısından değerlendirilmesi ' + c('varol') + ' ve 6 Şubat 2023 Kahramanmaraş merkezli depremlerde Malatya’daki ölümler ' + c('oruc') + ' incelenmiştir. '
  'Bu bağlamda Türk popülasyonuna özgü, güncel ve bilgisayarlı tomografiyle uygulanabilir cinsiyet tahmini standartları, hem parçalı kalıntılarda hem de ölüm sonrası bilgisayarlı tomografinin kullanıldığı olgularda uygulama değeri taşımaktadır.')
P('Başka popülasyonlardan alınan denklemlerin uygulanmasında cinsiyete göre yönlü yanlılık sık görülmektedir; İtalyan örnekleminde Walker denklemleri erkeklerde %90–96, kadınlarda ise yalnızca %56–78 doğruluk vermiştir ' + c('cappella') + '. '
  f'Bu çalışmanın fonksiyonunda erkek (%{v(bl.duyarlilik)}) ve kadın (%{v(bl.ozgulluk)}) doğrulukları arasındaki fark {v(abs(bl.duyarlilik-bl.ozgulluk))} puanla sınırlı kalmıştır; yani fonksiyon iki cinsiyeti dengeli olarak sınıflamaktadır.')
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
H2('HİPOTEZLERİN DEĞERLENDİRİLMESİ')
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

_tb = [b for b in K if b.get('k') in ('pop', 'orman')]; K = [b for b in K if b.get('k') not in ('pop', 'orman')]
_i = next(i for i, b in enumerate(K) if b['t'] == 'h' and 'YAYIMLANMIŞ ÖLÇÜTLER' in b['x']); K = K[:_i] + _tb + K[_i:]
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
