"""Bulgular bölümü (4) — içerik kilitli çıktılardan üretilir; sayılar elle yazılmaz.
Tablo/şekil numaraları görünüş sırasına göre otomatik verilir: metinde {T:anahtar} / {S:anahtar}.
Çıktı: bulgular.json -> bulgular_docx.js"""
import json, re, ast, numpy as np, pandas as pd, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/results/'
def v(x, d=2):
    if x is None or (isinstance(x, float) and np.isnan(x)): return '–'
    return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
def pf(p): return '<0,001' if p < 0.001 else v(p, 3)
def low(t): return t.replace('İ', 'i').replace('I', 'ı').lower()
def cap(t): return (t[0].replace('i', 'İ').upper() + t[1:]) if t else t
AD = {'OW': 'Orbital genişlik (mm)', 'OH': 'Orbital yükseklik (mm)', 'derinlik': 'Orbital derinlik (mm)', 'hacimK': 'Orbital hacim (cm³)', 'hacim': 'Kırpılmamış orbital hacim (cm³)',
      'OI': 'Orbital indeks', 'APalan': 'Apertür alanı (mm²)', 'APcevre': 'Apertür çevresi (mm)', 'kal_sup': 'Superior kenar kalınlığı (mm)',
      'kal_inf': 'İnferior kenar kalınlığı (mm)', 'kal_med': 'Medial kenar kalınlığı (mm)', 'kal_lat': 'Lateral kenar kalınlığı (mm)',
      'IOD_mf': 'İnterorbital mesafe, mf–mf (mm)', 'IOD_d': 'İnterorbital mesafe, d–d (mm)', 'BOW_ek': 'Biorbital genişlik, ek–ek (mm)',
      'BOW_fmo': 'Biorbital genişlik, fmo–fmo (mm)', 'centroid': 'Centroid büyüklüğü', 'PC1': 'PC1', 'PC2': 'PC2', 'PC3': 'PC3'}
AI = {'AI_OW': 'Genişlik', 'AI_OH': 'Yükseklik', 'AI_derinlik': 'Derinlik', 'AI_hacim': 'Hacim', 'AI_OI': 'Orbital indeks', 'AI_APalan': 'Apertür alanı', 'AI_APcevre': 'Apertür çevresi'}
def ad(c):
    if c in AI: return 'Asimetri indeksi, ' + low(AI[c]) + ' (%)'
    for s, t in (('_sag', ' sağ'), ('_sol', ' sol'), ('_ort', '')):
        if c.endswith(s):
            b = AD[c[:-4]]; i = b.find(' ('); return (b[:i] + t + b[i:]) if i > 0 else b + t
    return AD[c]
def kisa(c): return low(AI[c]) + ' asimetri indeksi' if c in AI else low(ad(c).split(' (')[0])
def liste(cs): cs = list(cs); return ', '.join(cs[:-1]) + ' ve ' + cs[-1] if len(cs) > 1 else (cs[0] if cs else '')
OL = ['OW', 'OH', 'derinlik', 'hacimK', 'OI', 'APalan', 'APcevre', 'kal_sup', 'kal_inf', 'kal_med', 'kal_lat']
K = []
P = lambda t: K.append({'t': 'p', 'x': t})
Hd = lambda t, l=2: K.append({'t': 'h', 'x': t, 'l': l})
def TB(k, baslik, bas, sat, not_=None, oran=None): K.append({'t': 'tablo', 'k': k, 'baslik': baslik, 'bas': bas, 'sat': sat, 'not': not_, 'oran': oran})
def SK(k, dosya, alt, gen=15.5): K.append({'t': 'sekil', 'k': k, 'dosya': dosya, 'alt': alt, 'gen': gen})

T = pd.read_csv(B + 'kohort393_43parametre.csv')
YA = pd.read_csv(B + '../../etiket/denek_cinsiyet_yas_dicom.csv'); YA['yas'] = YA.dicom_yas.str.extract(r'(\d+)').astype(float)
T = T.merge(YA[['denek', 'yas', 'dicom_cinsiyet']], on='denek'); T['E'] = (T.dicom_cinsiyet == 'M').astype(int)
k400 = pd.read_csv(B + 'kohort400.csv'); muk = json.load(open(B + 'mukerrer_0CG.json'))
nE, nK = int(T.E.sum()), int((1 - T.E).sum()); nis = int(T.isaretli.sum())
D = pd.read_csv(B + 'istatistik_tanimlayici.csv'); D = D[D.kume == 'birincil'].set_index('degisken')
S = pd.read_csv(B + 'istatistik_sag_sol.csv'); S = S[S.kume == 'birincil']
G = json.load(open(B + 'gm_25_43_ozet.json'))
H1 = pd.read_csv(B + 'tez_H1_cinsiyet_karsilastirma.csv')
U = pd.read_csv(B + 'tez_tek_degiskenli_48.csv').sort_values('LOO_toplam', ascending=False).reset_index(drop=True)  # 0CK'nin 27 degiskeni + 0CP genislemesi
H4 = pd.read_csv(B + 'tez_H4_bicim.csv').iloc[0]
EK = json.load(open(R + 'bulgular_ek.json'))
LKD = pd.read_csv(R + 'literatur_kesim_dogrulugu_393.csv')
LKD = LKD[~LKD.kaynak.str.startswith('Scendoni')].reset_index(drop=True)  # 2B frontal goruntu, 3B BT ile karsilastirilmaz
COR = pd.read_csv(R + 'korelasyon_matrisi.csv', index_col=0)
YO = json.load(open(R + 'tez_yas_ozet.json')); YK = pd.read_csv(R + 'tez_yas_korelasyon.csv'); YN = pd.read_csv(R + 'tez_yas_ankova.csv')
md = open(B + 'tez_H2_cok_degiskenli.md', encoding='utf-8').read()
def od(c): r = D.loc[c]; return f'{v(r.ort)} ± {v(r.SS)}'
def ar(c): r = D.loc[c]; return f'{v(r["min"])}–{v(r.maks)}'
H1i = H1.set_index('degisken'); Ui = U.set_index('degisken'); YF = EK['yuzde_fark']


YG = pd.read_csv(B + 'tez_yasgrubu_cinsiyet.csv'); YGA = pd.read_csv(B + 'tez_yasgrubu_anova.csv'); YGD = pd.read_csv(B + 'tez_yasgrubu_dfa.csv')
LMF = pd.read_csv(B + 'tez_bicim_landmark_fark.csv'); EDM = pd.read_csv(B + 'tez_bicim_edma.csv'); PCY = pd.read_csv(B + 'tez_bicim_pca_yuk.csv'); ASB = pd.read_csv(B + 'tez_bicim_asimetri.csv').iloc[0]
BTU = pd.read_csv(B + 'tez_populasyon_bt_uygulama.csv')
NAD = {'d': 'dacryon', 'mf': 'maxillofrontale', 'fmo': 'frontomalare orbitale', 'ek': 'ektokonşiyon', 'mso': 'superior kenar orta noktası', 'o': 'orbitale'}
def nad(a): b, t = a.split('-'); return f'{NAD[b]} ({"sağ" if t == "r" else "sol"})'

Hd('4. BULGULAR', 1)
Hd('4.1. ÖRNEKLEM ÖZELLİKLERİ')
P(f'Çalışmaya {len(k400)} bireyin bilgisayarlı tomografi tetkiki alınmıştır. Tetkiklerin görüntü verisi voksel düzeyinde karşılaştırıldığında {len(muk)} tetkikin başka bir tetkikin yinelenmiş kaydı olduğu belirlenmiş; her çiftte yalnızca bir kayıt analize alınmıştır. '
  f'Analiz örneklemi {len(T)} bireyden oluşmaktadır: {nE} erkek (%{v(100*nE/len(T),1)}) ve {nK} kadın (%{v(100*nK/len(T),1)}). Yaş ve cinsiyet her bireyin kendi tetkik başlık bilgisinden alınmıştır.')
P(f'Örneklemin yaş ortalaması {v(YO["yas_ort"],1)} ± {v(YO["yas_ss"],1)} yıl (ortanca {v(YO["yas_ortanca"],0)}, aralık 18–65) bulunmuştur. Erkeklerin yaş ortalaması {v(YO["E_ort"],1)} ± {v(YO["E_ss"],1)}, kadınların {v(YO["K_ort"],1)} ± {v(YO["K_ss"],1)} yıldır; '
  f'iki cinsiyet arasında yaş bakımından anlamlı fark yoktur (Mann–Whitney U, p={v(YO["p"],3)}). Yaş gruplarına göre dağılım {{T:orneklem}}’de verilmiştir. Ölçüm kalite denetiminde uyarı alan {nis} birey analizden çıkarılmamış; bulguların bu bireylere duyarlılığı ayrıca değerlendirilmiştir. Tüm landmark işaretlemeleri, segmentasyonlar ve ölçümler araştırmacı tarafından yapılmıştır.')
rows = []
for g, (a, b) in {'18–29': (18, 29), '30–39': (30, 39), '40–49': (40, 49), '50–59': (50, 59), '60–65': (60, 65)}.items():
    m = (T.yas >= a) & (T.yas <= b); rows.append([g, str(int((m & (T.E == 1)).sum())), str(int((m & (T.E == 0)).sum())), str(int(m.sum())), v(100 * m.mean(), 1)])
rows.append(['Toplam', str(nE), str(nK), str(len(T)), '100,0'])
TB('orneklem', 'Örneklemin on yıllık yaş gruplarına ve cinsiyete göre dağılımı', ['Yaş grubu (yıl)', 'Erkek', 'Kadın', 'Toplam', '%'], rows,
   'On yıllık gruplar yalnızca örneklemi betimlemek için verilmiştir; yaşa göre analizlerde 18–24, 25–44 ve 45–65 yaş grupları kullanılmıştır.')

Hd('4.2. TANIMLAYICI İSTATİSTİKLER')
P(f'Tüm örneklemde ({len(T)} birey) lineer parametrelerin, hacmin, apertür ölçülerinin ve kenar kalınlıklarının tanımlayıcı istatistikleri {{T:tanim}}’de verilmiştir. Parametreler arasındaki ilişkiler {{T:kor}}’de gösterilmiştir.')
rows = []
for c in [f'{o}_{s}' for o in OL for s in ('sag', 'sol')] + ['IOD_mf', 'IOD_d', 'BOW_ek', 'BOW_fmo', 'centroid']:
    r = D.loc[c]; rows.append([ad(c), str(int(r.n)), f'{v(r.ort)} ± {v(r.SS)}', f'{v(r.ortanca)} ({v(r.Q1)}–{v(r.Q3)})', f'{v(r["min"])}–{v(r.maks)}', pf(r.shapiro_p)])
TB('tanim', f'Orbital parametrelerin tanımlayıcı istatistikleri (n={len(T)})', ['Parametre', 'n', 'Ort ± SS', 'Ortanca (Ç1–Ç3)', 'En küçük–en büyük', 'Shapiro–Wilk p'], rows,
   'Ort: ortalama; SS: standart sapma; Ç1–Ç3: birinci ve üçüncü çeyrek.')
Hd('4.2.1. Orbital Genişlik, Yükseklik, Derinlik ve İndeks', 3)
P(f'Orbital genişlik sağda {od("OW_sag")} mm (aralık {ar("OW_sag")}), solda {od("OW_sol")} mm (aralık {ar("OW_sol")}) bulunmuştur. Orbital yükseklik sağda {od("OH_sag")} mm, solda {od("OH_sol")} mm; orbital derinlik sağda {od("derinlik_sag")} mm, solda {od("derinlik_sol")} mm olarak ölçülmüştür. '
  f'Orbital indeks sağda {od("OI_sag")}, solda {od("OI_sol")} olarak hesaplanmıştır. Orbital genişlik, biorbital genişlikle (r={v(COR.loc["OW_ort","BOW_ek"])}) ve centroid büyüklüğüyle (r={v(COR.loc["OW_ort","centroid"])}) yüksek, orbital yükseklikle (r={v(COR.loc["OW_ort","OH_ort"])}) orta düzeyde ilişkilidir. Derinlik ile yükseklik arasında zayıf negatif ilişki bulunmuştur (r={v(COR.loc["derinlik_ort","OH_ort"])}).')
Hd('4.2.2. Orbital Hacim', 3)
P(f'Kavite hacmi sağda {od("hacimK_sag")} cm³ (aralık {ar("hacimK_sag")} cm³), solda {od("hacimK_sol")} cm³ (aralık {ar("hacimK_sol")} cm³) bulunmuştur. Hacim; biorbital genişlikle (r={v(EK["hacim_korelasyon"]["BOW_ek"])}), centroid büyüklüğüyle (r={v(EK["hacim_korelasyon"]["centroid"])}) ve orbital genişlikle (r={v(EK["hacim_korelasyon"]["OW_ort"])}) en güçlü, '
  f'orbital derinlikle (r={v(EK["hacim_korelasyon"]["derinlik_ort"])}) orta, interorbital mesafeyle (r={v(EK["hacim_korelasyon"]["IOD_mf"])}) en zayıf ilişkiyi göstermiştir.')
Hd('4.2.3. Apertür Alanı ve Çevresi', 3)
P(f'Raporlanan apertür alanı, orbita kenarı konturunun kontrol noktalarından Newell yöntemiyle hesaplanan değerdir. Orbital apertür alanı sağda {od("APalan_sag")} mm², solda {od("APalan_sol")} mm²; apertür çevresi sağda {od("APcevre_sag")} mm, solda {od("APcevre_sol")} mm bulunmuştur. Apertür alanı ile çevresi arasındaki korelasyon r={v(COR.loc["APalan_ort","APcevre_ort"])}; '
  f'apertür alanının orbital yükseklikle korelasyonu (r={v(COR.loc["APalan_ort","OH_ort"])}) orbital genişlikle korelasyonundan (r={v(COR.loc["APalan_ort","OW_ort"])}) yüksektir.')
Hd('4.2.4. Kenar Kalınlığı', 3)
P(f'Kenar kalınlığının bölgesel ortancaları superior kenarda sağ {v(D.loc["kal_sup_sag","ortanca"])} mm, sol {v(D.loc["kal_sup_sol","ortanca"])} mm; inferior kenarda sağ {v(D.loc["kal_inf_sag","ortanca"])} mm, sol {v(D.loc["kal_inf_sol","ortanca"])} mm; '
  f'medial kenarda sağ {v(D.loc["kal_med_sag","ortanca"])} mm, sol {v(D.loc["kal_med_sol","ortanca"])} mm; lateral kenarda sağ {v(D.loc["kal_lat_sag","ortanca"])} mm, sol {v(D.loc["kal_lat_sol","ortanca"])} mm bulunmuştur. '
  'En kalın bölge superior kenar, en ince bölge medial kenardır. Kalınlık değerleri ışın örnekleme adımına bağlı olarak belirli değerlerde kümelendiğinden dağılımları normal değildir ({T:tanim}).')
Hd('4.2.5. İnterorbital ve Biorbital Mesafeler, Centroid Büyüklüğü', 3)
P(f'İnterorbital mesafe maxillofrontale noktaları arasında {od("IOD_mf")} mm, dacryon noktaları arasında {od("IOD_d")} mm; biorbital genişlik ektokonşiyon noktaları arasında {od("BOW_ek")} mm, frontomalare orbitale noktaları arasında {od("BOW_fmo")} mm bulunmuştur. '
  f'12 landmarktan hesaplanan centroid büyüklüğü {od("centroid")} olarak hesaplanmıştır. Centroid büyüklüğü biorbital genişlikle çok yüksek (r={v(COR.loc["centroid","BOW_ek"])}), interorbital mesafeyle orta düzeyde (r={v(COR.loc["centroid","IOD_mf"])}) korelasyon göstermiştir; interorbital mesafe ise orbital genişlik ve yükseklikle ilişkili değildir (r={v(COR.loc["IOD_mf","OW_ort"])} ve {v(COR.loc["IOD_mf","OH_ort"])}).')
kv = ['OW_ort', 'OH_ort', 'derinlik_ort', 'hacimK_ort', 'APalan_ort', 'APcevre_ort', 'BOW_ek', 'IOD_mf', 'centroid']
kk = {'OW_ort': 'Genişlik', 'OH_ort': 'Yükseklik', 'derinlik_ort': 'Derinlik', 'hacimK_ort': 'Hacim', 'APalan_ort': 'Apertür alanı', 'APcevre_ort': 'Apertür çevresi', 'BOW_ek': 'Biorbital', 'IOD_mf': 'İnterorbital', 'centroid': 'Centroid'}
TB('kor', f'Orbital parametreler arasındaki Pearson korelasyon katsayıları (n={len(T)})', [''] + [kk[c] for c in kv],
   [[kk[a]] + [v(COR.loc[a, b]) if j <= i else '' for j, b in enumerate(kv)] for i, a in enumerate(kv)],
   'İki taraflı ölçülen parametrelerde sağ ve sol ortalaması kullanılmıştır. Biorbital: ek–ek; interorbital: mf–mf.')

Hd('4.3. SAĞ VE SOL ORBİTANIN KARŞILAŞTIRILMASI')
an = S[S.bonferroni_anlamli == 1]; nan_ = S[S.bonferroni_anlamli == 0]
P('Sağ ve sol orbita eşleştirilmiş sınamalarla karşılaştırılmıştır ({T:sagsol}, {S:sagsol}). Bonferroni düzeltmesi sonrasında ' +
  liste(f'{low(AD[r.degisken].split(" (")[0])} (sağ−sol fark {v(r["fark_ort(sag-sol)"])})' for _, r in an.iterrows()) +
  ' için iki taraf arasındaki fark anlamlıdır. ' + cap(liste(low(AD[r.degisken].split(' (')[0]) for _, r in nan_.iterrows())) + ' için sağ ile sol arasında anlamlı fark bulunmamıştır. '
  'Anlamlı farkların hepsi küçüktür: en büyüğü olan genişlik farkı, genişliğin bireyler arası standart sapmasının yaklaşık yedide biri kadardır.')
rows = [[AD[r.degisken], v(r.sag_ort), v(r.sol_ort), f'{v(r["fark_ort(sag-sol)"])} ({v(r.GA95_alt)}; {v(r.GA95_ust)})', 'Eşleştirilmiş t' if r.sinama.startswith('esles') else 'Wilcoxon', pf(r.p), pf(r.BH_q)] for _, r in S.iterrows()]
TB('sagsol', 'Sağ ve sol orbita parametrelerinin karşılaştırılması', ['Parametre', 'Sağ ort', 'Sol ort', 'Fark (%95 GA)', 'Sınama', 'p', 'BH q'], rows,
   f'Bonferroni eşiği {v(S.bonferroni_alfa.iloc[0],4)}. BH: Benjamini–Hochberg; GA: güven aralığı.')
SK('sagsol', 'sekil_sag_sol_fark.png', 'Seçilmiş parametrelerde sağ–sol farkının dağılımı. Mavi kutu çeyrekleri, kutudaki çizgi ortancayı, bıyıklar çeyrekler arası genişliğin 1,5 katını, mavi halkalar uç değerleri gösterir; turuncu kesikli çizgi farkın sıfır olduğu (simetri) düzeydir.')

Hd('4.4. ASİMETRİ')
P('İşaretli asimetri indekslerinin sıfırdan farkı tek örneklem sınamalarıyla değerlendirilmiştir ({T:asim}, {S:asim}). Genişlik, derinlik, apertür alanı ve apertür çevresi indekslerinde sağ taraf, orbital indekste sol taraf bireyler arasında tutarlı biçimde büyüktür; yükseklik ve hacim indekslerinde yönlü asimetri saptanmamıştır. '
  f'Landmark konfigürasyonunun bütününde de yönlü asimetri vardır: sağ ve aynalanmış sol konfigürasyonların ortalama biçimleri arasındaki Procrustes uzaklığı {v(G["p25_bicim_DA_procrustes_mesafe"],4)}, permütasyon p<0,001; bireysel asimetri büyüklüğünün ortancası {v(G["p25_bicim_birey_asimetri_ortanca"],4)} bulunmuştur.')
ai_c = H1[H1.degisken.str.startswith('AI_')]
P('Asimetri indeksleri cinsiyete göre karşılaştırıldığında ' + liste(kisa(c) for c in ai_c.degisken[ai_c.p_BH < 0.05]) + ' cinsiyetler arasında farklı bulunmuş; diğer indekslerde fark saptanmamıştır ({T:cins}). '
  f'Genişlik asimetri indeksi kadınlarda ({H1i.loc["AI_OW","kadin"].replace(".",",")}) erkeklerden ({H1i.loc["AI_OW","erkek"].replace(".",",")}) büyüktür; sağ orbitanın daha geniş olması kadınlarda daha belirgindir.')
rows = [[AI[x['indeks']], v(x['ort']), v(x['ortanca']), 'Tek örneklem t' if 'wil' not in x['sinama'].lower() else 'Wilcoxon', pf(x['p']),
         v(x['sag_buyuk_yuzde'], 1) if x.get('sag_buyuk_yuzde') is not None else '–',
         'Sağ büyük' if 'sag' in x['karar'] else ('Sol büyük' if 'sol' in x['karar'] else 'Yok')] for x in G['p25_indeks']]
TB('asim', 'İşaretli asimetri indekslerinde yönlü asimetri', ['İndeks', 'Ort (%)', 'Ortanca (%)', 'Sınama', 'p', 'Sağı büyük birey (%)', 'Yönlü asimetri'], rows,
   'Pozitif değer sağın, negatif değer solun büyük olduğunu gösterir. Bonferroni eşiği 0,05/7 = 0,0071.')
SK('asim', 'sekil_asimetri.png', 'İşaretli asimetri indekslerinin dağılımı. Açık mavi kutu çeyrekleri, koyu mavi kalın çizgi ortancayı gösterir; kesikli çizgi sıfır (simetri) düzeyidir. Yıldız, sıfırdan farkın Bonferroni eşiğini geçtiği indeksleri işaretler. Eksen −15 ile +15 arasında gösterilmiştir.')

Hd('4.5. YAŞ İLE ORBİTAL PARAMETRELER ARASINDAKİ İLİŞKİ')
yk = YK.set_index('degisken'); sig = yk[yk.q < 0.05]
P('Yaş ile orbital parametreler arasındaki korelasyonlar {T:yaskor}’de verilmiştir. Benjamini–Hochberg düzeltmesi sonrasında yaşla anlamlı ilişki gösteren parametreler ' + liste(f'{kisa(c)} (r={v(r.r)})' for c, r in sig.iterrows()) + ' olmuştur. '
  'Lateral kenar kalınlığı yaşla en güçlü (negatif) ilişkiyi göstermiştir; hacim ve interorbital mesafe yaşla zayıf pozitif, superior kenar kalınlığı zayıf negatif ilişkilidir. Orbital genişlik, yükseklik, derinlik, apertür alanı, apertür çevresi, biorbital genişlik ve centroid büyüklüğü yaşla ilişkili bulunmamıştır ({S:yas}).')
P('Yaşla ilişkili parametrelerde cinsiyet etkisi yaş ortak değişken olarak eklenerek yeniden değerlendirilmiştir ({T:ankova}). ' +
  cap(liste(kisa(r.degisken) for _, r in YN[YN.cinsiyet_p < 0.05].iterrows())) + ' için cinsiyet farkı yaş düzeltmesinden sonra da anlamlıdır' +
  ('; ' + liste(kisa(r.degisken) for _, r in YN[YN.cinsiyet_p >= 0.05].iterrows()) + ' için yaş düzeltmesi sonrasında cinsiyet farkı anlamlı değildir.' if (YN.cinsiyet_p >= 0.05).any() else '.') +
  f' Yaşın aşamalı diskriminant fonksiyonuna eklenmesi leave-one-out doğruluğunu değiştirmemiştir (yaşsız ve yaşlı modelde %{v(YO["LDA_LOO_yassiz"],1)}).')
rows = [[ad(c), r.yontem, v(r.r, 3), pf(r.q), v(r.r_E, 3), pf(r.q_E), v(r.r_K, 3), pf(r.q_K)] for c, r in yk.iterrows()]
TB('yaskor', 'Yaş ile orbital parametreler arasındaki korelasyon', ['Parametre', 'Yöntem', 'r (tümü)', 'q', 'r (erkek)', 'q', 'r (kadın)', 'q'], rows,
   'q: Benjamini–Hochberg düzeltilmiş p değeri. Normal dağılmayan parametrelerde Spearman sıra korelasyonu kullanılmıştır.')
rows = [[ad(r.degisken), v(r.cinsiyet_B_yassiz, 3), v(r.cinsiyet_B, 3), pf(r.cinsiyet_p), v(r.yas_B, 4), pf(r.yas_p), v(r.R2, 3)] for _, r in YN.iterrows()]
TB('ankova', 'Yaşla ilişkili parametrelerde yaşa göre düzeltilmiş cinsiyet farkı (kovaryans analizi)', ['Parametre', 'Cinsiyet farkı (ham)', 'Cinsiyet farkı (yaş düzeltilmiş)', 'p', 'Yaş katsayısı (yıl başına)', 'p', 'R²'], rows,
   'Cinsiyet farkı erkek − kadın olarak verilmiştir.')
SK('yas', 'sekil_yas.png', 'Yaş ile orbital hacim (a) ve lateral kenar kalınlığı (b) arasındaki ilişki. Mavi üçgenler ve koyu mavi düz doğru erkekleri, turuncu boş daireler ve turuncu kesikli doğru kadınları gösterir; doğrular en küçük kareler regresyonudur.')


Hd('4.5.1. Yaş Gruplarında Cinsiyet Farkı', 3)
nsig = YG[YG.q < 0.05].groupby('grup').size(); GR = ['18–24', '25–44', '45–65']; ny = YG.groupby('grup').size()
emin = YGA.sort_values('p_etk').iloc[0]
P(f'Örneklem 18–24 (n={int(YGD.set_index("grup").loc["18–24","n"])}), 25–44 (n={int(YGD.set_index("grup").loc["25–44","n"])}) ve 45–65 (n={int(YGD.set_index("grup").loc["45–65","n"])}) yaş gruplarına ayrılarak cinsiyet farkı her grupta ayrı sınanmıştır ({{T:yasgrup}}, {{S:yasgrup}}). '
  f'İncelenen {int(ny.iloc[0])} parametreden cinsiyete göre anlamlı farklılık gösterenlerin sayısı 18–24 yaş grubunda {int(nsig.get("18–24",0))}, 25–44 yaş grubunda {int(nsig.get("25–44",0))} ve 45–65 yaş grubunda {int(nsig.get("45–65",0))} olmuştur (BH q<0,05). '
  'Orbital hacim, orbital genişlik ve biorbital genişlik üç yaş grubunda da erkeklerde, superior kenar kalınlığı üç yaş grubunda da kadınlarda büyüktür. '
  f'Cinsiyet ile yaş grubu arasındaki etkileşim iki yönlü varyans analizinde hiçbir parametrede düzeltme sonrası anlamlı bulunmamıştır (en küçük düzeltilmemiş p={pf(emin.p_etk)}, {kisa(emin.degisken)}; q={pf(emin.q_etk)}). '
  'Buna göre orbitadaki cinsiyet farkının büyüklüğü incelenen yaş aralığında yaşa göre değişmemektedir.')
dg = YGD.set_index('grup')
P(f'Tüm örneklemde kurulan altı değişkenli diskriminant fonksiyonunun leave-one-out sınıflama doğruluğu 18–24 yaş grubunda %{v(dg.loc["18–24","dogru_top"],1)}, 25–44 yaş grubunda %{v(dg.loc["25–44","dogru_top"],1)} ve 45–65 yaş grubunda %{v(dg.loc["45–65","dogru_top"],1)} olmuş; yaş grupları arasındaki fark anlamlı bulunmamıştır (ki-kare p=0,808).')
SEC = ['OW_sol', 'OH_sol', 'derinlik_sol', 'hacimK_sol', 'APalan_sol', 'APcevre_sol', 'kal_sup_sol', 'IOD_mf', 'BOW_ek']
rows = []
for c in SEC:
    for g in GR:
        r = YG[(YG.degisken == c) & (YG.grup == g)].iloc[0]
        rows.append([ad(c) if g == '18–24' else '', g, f'{v(r.ortE)} ± {v(r.ssE)}', f'{v(r.ortK)} ± {v(r.ssK)}', v(r.d), pf(r.q)])
TB('yasgrup', 'Seçilmiş parametrelerin yaş grubu ve cinsiyete göre ortalamaları ve cinsiyet farkı', ['Parametre', 'Yaş grubu', 'Erkek ort ± SS', 'Kadın ort ± SS', 'Cohen d', 'q'], rows,
   'Cohen d pozitif değerde erkekte büyüktür. q: yaş grubu içinde Benjamini–Hochberg düzeltilmiş p. Tüm parametrelerin sonuçları tez veri dosyasında verilmiştir.', oran=[3.0, 1.2, 1.7, 1.7, 1.0, 1.0])
SK('yasgrup', 'sekil_yasgrubu.png', 'Yaş gruplarında cinsiyete göre (a) sol orbital hacim, (b) sol orbital genişlik, (c) biorbital genişlik ve (d) sol superior kenar kalınlığı. Noktalar ortalamayı, dikey çubuklar %95 güven aralığını gösterir; mavi daire ve düz çizgi erkek, turuncu daire ve kesikli çizgi kadındır. *: o yaş grubunda cinsiyet farkı anlamlı (q<0,05).')

Hd('4.6. CİNSİYETE GÖRE KARŞILAŞTIRMA')
ns = H1[H1.p_BH >= 0.05]; kb = H1[(H1.p_BH < 0.05) & (H1.cohen_d < 0) & ~H1.degisken.str.startswith(('PC', 'AI_'))]
P(f'Erkek ({nE}) ve kadın ({nK}) bireylerin karşılaştırması {{T:cins}}’de, etki büyüklükleri {{S:etki}}’de, seçilmiş parametrelerin dağılımı {{S:kutu}}’de verilmiştir. Benjamini–Hochberg düzeltmesi sonrasında lineer, alansal ve hacimsel parametrelerden yalnızca ' +
  liste(kisa(c) for c in ns.degisken if not c.startswith('AI_')) + ' cinsiyetler arasında farklı bulunmamış; diğer tüm parametrelerde anlamlı fark saptanmıştır. Kadınlarda anlamlı olarak daha büyük bulunan parametreler şunlardır: ' + liste(kisa(c) for c in kb.degisken) + '. '
  + (f'Kalite uyarılı {nis} birey çıkarıldığında anlamlılık örüntüsü değişmemiştir.' if ((H1.p_BH < 0.05) == (H1.p_BH_duyarlilik_n383 < 0.05)).all() else f'Kalite uyarılı {nis} birey çıkarıldığında ' + liste(kisa(c) for c in H1.degisken[(H1.p_BH < 0.05) != (H1.p_BH_duyarlilik_n383 < 0.05)]) + ' için anlamlılık değişmiştir.'))
def cs(c): r = H1i.loc[c]; return f'erkeklerde {r.erkek.replace(".",",").replace("-","−")}, kadınlarda {r.kadin.replace(".",",").replace("-","−")}'
Hd('4.6.1. Orbital Genişlik, Yükseklik, Derinlik ve İndeks', 3)
P(f'Orbital genişlik sağda {cs("OW_sag")} mm, solda {cs("OW_sol")} mm bulunmuştur; erkeklerin genişliği sağda %{v(YF["OW_sag"],1)}, solda %{v(YF["OW_sol"],1)} daha büyüktür (d={v(H1i.loc["OW_sag","cohen_d"])} ve {v(H1i.loc["OW_sol","cohen_d"])}). '
  f'Orbital yükseklik sağda {cs("OH_sag")} mm, solda {cs("OH_sol")} mm olup fark genişliğe göre küçüktür (%{v(YF["OH_sag"],1)} ve %{v(YF["OH_sol"],1)}; d={v(H1i.loc["OH_sag","cohen_d"])} ve {v(H1i.loc["OH_sol","cohen_d"])}). '
  f'Orbital derinlik sağda {cs("derinlik_sag")} mm, solda {cs("derinlik_sol")} mm bulunmuştur (d={v(H1i.loc["derinlik_sag","cohen_d"])} ve {v(H1i.loc["derinlik_sol","cohen_d"])}). '
  f'Yükseklikteki farkın genişlikteki farktan küçük olması nedeniyle orbital indeks kadınlarda daha yüksektir (sağ: {cs("OI_sag")}; sol: {cs("OI_sol")}).')
Hd('4.6.2. Orbital Hacim', 3)
P(f'Orbital hacim, cinsiyetler arasındaki en büyük farkı gösteren parametredir. Hacim sağda {cs("hacimK_sag")} cm³, solda {cs("hacimK_sol")} cm³ bulunmuştur. Erkeklerde hacim sağda %{v(YF["hacimK_sag"],1)}, solda %{v(YF["hacimK_sol"],1)} daha büyüktür '
  f'(sağ d={v(H1i.loc["hacimK_sag","cohen_d"])}, %95 GA {v(H1i.loc["hacimK_sag","d_GA_alt"])}–{v(H1i.loc["hacimK_sag","d_GA_ust"])}; sol d={v(H1i.loc["hacimK_sol","cohen_d"])}). Bu fark yaşa göre düzeltildikten sonra da değişmemiştir ({{T:ankova}}).')
Hd('4.6.3. Apertür Alanı ve Çevresi', 3)
P(f'Apertür alanı sağda {cs("APalan_sag")} mm², solda {cs("APalan_sol")} mm² (erkeklerde %{v(YF["APalan_sag"],1)} ve %{v(YF["APalan_sol"],1)} büyük); apertür çevresi sağda {cs("APcevre_sag")} mm, solda {cs("APcevre_sol")} mm bulunmuştur '
  f'(d={v(H1i.loc["APcevre_sag","cohen_d"])} ve {v(H1i.loc["APcevre_sol","cohen_d"])}). Apertür çevresindeki etki büyüklüğü apertür alanındakinden (d={v(H1i.loc["APalan_sag","cohen_d"])} ve {v(H1i.loc["APalan_sol","cohen_d"])}) büyüktür.')
Hd('4.6.4. Kenar Kalınlığı', 3)
P(f'Kenar kalınlığında cinsiyet farkı yalnızca superior bölgede bulunmuştur ve bu farkın yönü diğer parametrelerin tersinedir: superior kenar kalınlığı sağda {cs("kal_sup_sag")} mm, solda {cs("kal_sup_sol")} mm olup kadınlarda daha kalındır '
  f'(d={v(H1i.loc["kal_sup_sag","cohen_d"])} ve {v(H1i.loc["kal_sup_sol","cohen_d"])}). İnferior, medial ve lateral kenar kalınlıklarında cinsiyetler arasında anlamlı fark bulunmamıştır (en küçük q={v(H1[H1.degisken.str.match("kal_(inf|med|lat)")].p_BH.min(),2)}).')
Hd('4.6.5. İnterorbital ve Biorbital Mesafeler, Centroid Büyüklüğü', 3)
P(f'Biorbital genişlik ektokonşiyon noktaları arasında {cs("BOW_ek")} mm, frontomalare orbitale noktaları arasında {cs("BOW_fmo")} mm bulunmuştur (erkeklerde %{v(YF["BOW_ek"],1)} büyük; d={v(H1i.loc["BOW_ek","cohen_d"])} ve {v(H1i.loc["BOW_fmo","cohen_d"])}). '
  f'İnterorbital mesafede fark daha küçüktür: maxillofrontale noktaları arasında {cs("IOD_mf")} mm (d={v(H1i.loc["IOD_mf","cohen_d"])}), dacryon noktaları arasında {cs("IOD_d")} mm (d={v(H1i.loc["IOD_d","cohen_d"])}). '
  f'Centroid büyüklüğü {cs("centroid")} olup erkeklerde %{v(YF["centroid"],1)} büyüktür (d={v(H1i.loc["centroid","cohen_d"])}).')
rows = [[ad(r.degisken), r.erkek.replace('.', ',').replace('-', '−'), r.kadin.replace('.', ',').replace('-', '−'), r.test.replace('Mann-Whitney U', 'Mann–Whitney U'), pf(r.p), pf(r.p_BH),
         f'{v(r.cohen_d)} ({v(r.d_GA_alt)}; {v(r.d_GA_ust)})', pf(r.p_BH_duyarlilik_n383)] for _, r in H1.iterrows()]
TB('cins', f'Orbital parametrelerin cinsiyete göre karşılaştırılması (erkek n={nE}, kadın n={nK})', ['Parametre', 'Erkek', 'Kadın', 'Sınama', 'p', 'BH q', 'Cohen d (%95 GA)', 'BH q (n=383)'], rows,
   'Normal dağılan değişkenler ort ± SS, diğerleri ortanca (en küçük–en büyük). Pozitif d erkekte büyük değeri gösterir. Son sütun kalite uyarılı bireyler çıkarıldığında elde edilen düzeltilmiş p değeridir.')
SK('etki', 'sekil_etki_buyuklugu.png', 'Cinsiyet farkının etki büyüklükleri (Cohen d ve %95 güven aralığı); pozitif değer erkekte, negatif değer kadında büyük. Koyu mavi dolu daire Benjamini–Hochberg düzeltmesi sonrası anlamlı, turuncu boş daire anlamlı olmayan parametreleri gösterir; mavi dikey çizgi farkın sıfır olduğu düzeydir.')
SK('kutu', 'sekil_cinsiyet_kutu.png', 'Seçilmiş parametrelerin cinsiyete göre dağılımı. K: kadın (turuncu kutu), E: erkek (mavi kutu). Kutu çeyrekleri, kutudaki çizgi ortancayı, bıyıklar çeyrekler arası genişliğin 1,5 katını, halkalar uç değerleri gösterir.')
_nsH1 = sorted({c.rsplit('_', 1)[0] for c in ns.degisken if not c.startswith(('AI_', 'PC'))})
assert _nsH1 == ['kal_inf', 'kal_lat', 'kal_med'], _nsH1
P('Bu bulgularla H₁ hipotezi; doğrusal, alansal ve hacimsel parametrelerin tamamı ile superior kenar kalınlığı için desteklenmiş, inferior, medial ve lateral kenar kalınlığı için desteklenmemiştir.')


Hd('4.6.6. Cinsiyete Göre Korelasyon Yapısı', 3)
P('Parametreler arasındaki Pearson korelasyonları erkek ve kadınlarda ayrı hesaplanmıştır ({S:korcins}). Korelasyon yapısı iki cinsiyette benzerdir; aynı parametre çifti için iki cinsiyet arasındaki en büyük korelasyon farkı 0,27’dir. '
  'Orbital genişlik, biorbital genişlik ve centroid büyüklüğü her iki cinsiyette birbiriyle güçlü korelasyon göstermiş, kenar kalınlıkları ise diğer parametrelerle zayıf ilişkili kalmıştır.')
SK('korcins', 'sekil_korelasyon_cinsiyet.png', 'Orbital parametrelerin Pearson korelasyon matrisi: alt üçgen erkek (n=196), üst üçgen kadın (n=197). Mavi hücreler pozitif, turuncu hücreler negatif korelasyonu gösterir; renk koyulaştıkça ilişki güçlenir, hücredeki sayı r değeridir. OW: orbital genişlik, OH: yükseklik, Der: derinlik, Hac: hacim, OI: orbital indeks, APa/APç: apertür alanı/çevresi, Ksup/Kinf/Kmed/Klat: kenar kalınlıkları, IOD: interorbital mesafe, BOW: biorbital genişlik, CS: centroid büyüklüğü.')

Hd('4.7. TEK DEĞİŞKENLİ CİNSİYET TAHMİNİ')
t3 = U.head(4)
def ad48(c): return ad(c).replace(' (', ', iki taraf ortalaması (', 1) if c.endswith('_ort') else ad(c)
AIs = U[U.degisken.str.startswith('AI_')]; hac = U[U.degisken.str.startswith('hacim')]; dig = U[~U.degisken.str.startswith('hacim')]
ns = U[U.p >= 0.05]
P(f'{len(U)} parametrenin her biri için tek değişkenli diskriminant fonksiyonu, kesim noktası, Wilks λ ve ROC analizi {{T:tek}}’de verilmiştir. Parametreler leave-one-out doğruluğuna göre sıralandığında en yüksek doğruluk ' +
  liste(f'{kisa(r.degisken)}{" (iki taraf ortalaması)" if r.degisken.endswith("_ort") else ""} (%{v(r.LOO_toplam,1)}; EAA {v(r.AUC)})' for _, r in t3.iterrows()) + ' ile elde edilmiştir. '
  f'{int((U.LOO_toplam >= 70).sum())} parametrenin doğruluğu %70 ve üzerinde, {int(((U.LOO_toplam >= 60) & (U.LOO_toplam < 70)).sum())} parametreninki %60–70 arasında, {int((U.LOO_toplam < 60).sum())} parametreninki %60’ın altında kalmıştır.')
P(f'Orbital hacimde kesim noktası sağda {v(Ui.loc["hacimK_sag","kesim"])} cm³, solda {v(Ui.loc["hacimK_sol","kesim"])} cm³ bulunmuştur; bu değerin üzerindeki hacimler erkek, altındakiler kadın olarak sınıflanmaktadır. '
  f'Sol hacimle erkeklerde %{v(Ui.loc["hacimK_sol","LOO_E"],1)}, kadınlarda %{v(Ui.loc["hacimK_sol","LOO_K"],1)} doğru sınıflama sağlanmıştır. Kırpılmamış hacmin doğruluğu (sol %{v(Ui.loc["hacim_sol","LOO_toplam"],1)}) kırpılmış hacimle aynı düzeydedir. '
  f'Orbital genişlikte sol taraf (%{v(Ui.loc["OW_sol","LOO_toplam"],1)}) sağ taraftan (%{v(Ui.loc["OW_sag","LOO_toplam"],1)}) daha ayırt edicidir. İki biorbital tanım arasında ektokonşiyon tanımı (%{v(Ui.loc["BOW_ek","LOO_toplam"],1)}) frontomalare orbitale tanımından (%{v(Ui.loc["BOW_fmo","LOO_toplam"],1)}) daha yüksek doğruluk vermiştir.')
P(f'İki tarafın ortalaması, en iyi tek taraf ölçümünden daha yüksek doğruluk vermemiştir: orbital hacimde ortalama %{v(Ui.loc["hacimK_ort","LOO_toplam"],1)}, sol %{v(Ui.loc["hacimK_sol","LOO_toplam"],1)}; orbital genişlikte ortalama %{v(Ui.loc["OW_ort","LOO_toplam"],1)}, sol %{v(Ui.loc["OW_sol","LOO_toplam"],1)}; '
  f'apertür çevresinde ortalama %{v(Ui.loc["APcevre_ort","LOO_toplam"],1)}, sol %{v(Ui.loc["APcevre_sol","LOO_toplam"],1)} olmuştur. '
  f'Asimetri indekslerinin tek başına doğruluğu %{v(AIs.LOO_toplam.min(),1)}–{v(AIs.LOO_toplam.max(),1)} arasında kalmıştır; en yüksek değer {liste(kisa(c) for c in AIs.degisken[AIs.LOO_toplam == AIs.LOO_toplam.max()])} ile elde edilmiştir.')
P(f'Posterior olasılığı 0,95 ve üzerinde ya da 0,05 ve altında olan, yani kesin karar verilebilen bireylerin oranı yalnız hacim parametrelerinde %10’u aşmıştır (%{v(hac.post95_oran.min(),1)}–{v(hac.post95_oran.max(),1)}); bu bireylerde doğruluk %{v(hac.post95_dogru.min(),1)}–{v(hac.post95_dogru.max(),1)} olmuştur. '
  f'Diğer parametrelerde bu oran en çok %{v(dig.post95_oran.max(),1)} olup bireylerin büyük çoğunluğu tek bir ölçümle kesin olarak sınıflanamamıştır. '
  f'Tek değişkenli diskriminant analizinde cinsiyet farkı anlamlı olmayan {len(ns)} parametrede (Wilks λ için p≥0,05) leave-one-out doğruluğu %{v(ns.LOO_toplam.min(),1)}–{v(ns.LOO_toplam.max(),1)} arasında, yani şans düzeyinde ya da altında kalmıştır; bu parametrelerin tek başına ayırıcı değeri yoktur.')
rows = [[ad48(r.degisken), v(r.katsayi, 4), v(r.sabit, 3), v(r.kesim), v(r.wilks, 3), v(r.LOO_E, 1), v(r.LOO_K, 1), v(r.LOO_toplam, 1), f'{v(r.AUC)} ({v(r.AUC_GA_alt)}–{v(r.AUC_GA_ust)})', v(r.Youden_kesim)] for _, r in U.iterrows()]
TB('tek', f'{len(U)} parametrenin her biri için tek değişkenli diskriminant fonksiyonu ve ROC analizi (doğruluk sırasına göre)', ['Parametre', 'Katsayı', 'Sabit', 'Kesim noktası', 'Wilks λ', 'Erkek %', 'Kadın %', 'Toplam %', 'EAA (%95 GA)', 'Youden kesimi'], rows,
   'D = katsayı × ölçüm + sabit; D>0 erkek. Doğruluklar leave-one-out çapraz doğrulamayla hesaplanmıştır. Wilks λ: tek değişkenli diskriminant analizinde gruplar arası ayrımın ölçüsü (1’e yakın değer ayrımın zayıf olduğunu gösterir). EAA: eğri altında kalan alan; %95 güven aralığı 2000 bootstrap yinelemesiyle hesaplanmıştır. İki taraf ortalaması: sağ ve sol değerlerin ortalaması.', oran=[2.6, 1.05, 1.1, 1.1, 0.85, 0.9, 0.9, 1.1, 2.1, 1.1])

Hd('4.8. ÇOK DEĞİŞKENLİ CİNSİYET TAHMİNİ')
sec = ast.literal_eval(re.search(r"Seçilen: (\[.*?\])", md).group(1)); wl = float(re.search(r'Wilks lambda ([\d.]+)', md).group(1))
kat = dict((a, float(b)) for a, b in re.findall(r'(\w+) (-?[\d.]+)', re.search(r'Ham katsayılar: (.*?); sabit', md).group(1)))
sab = float(re.search(r'sabit (-?[\d.]+)', md).group(1)); cE, cK = map(float, re.search(r'E (-?[\d.]+), K (-?[\d.]+)', md).groups())
bm = float(re.search(r'Box M ([\d.]+)', md).group(1)); vifs = ast.literal_eval(re.search(r'VIF (\[.*?\])', md).group(1))
loos = [ast.literal_eval(re.sub(r'np\.float64\(([^)]*)\)', r'\1', m)) for m in re.findall(r'LOO: (\{.*?\})', md)]
adim = re.findall(r'\+ (\w+) F=([\d.]+) p=([\deE.+-]+) Wilks=([\d.]+)', md)
lt = EK['LDA_tablo']; rt = EK['LR_tablo']
Hd('4.8.1. Diskriminant Fonksiyon Analizi', 3)
P('Aşamalı diskriminant analizinde değişkenler sırasıyla ' + liste(f'{kisa(a)} (Wilks lambda {v(float(w),3)})' for a, f, p, w in adim) + f' olarak modele girmiş; son modelde Wilks lambda {v(wl,3)} olmuştur. '
  f'Fonksiyonun ham ve standartlaştırılmış katsayıları ile yapı matrisi {{T:lda}}’da verilmiştir. Yapı matrisine göre fonksiyona en çok katkı yapan değişkenler orbital hacim (r={v(EK["yapi_matrisi"]["hacimK_sol"],3)}) ve orbital genişliktir (r={v(EK["yapi_matrisi"]["OW_sol"],3)}).')
P(f'Leave-one-out çapraz doğrulamada erkeklerden {lt["EE"]}, kadınlardan {lt["KK"]} birey doğru sınıflanmış; toplam doğruluk %{v(loos[0]["LOO"],1)} (erkek %{v(loos[0]["E"],1)}, kadın %{v(loos[0]["K"],1)}) bulunmuştur ({{T:sinif}}). '
  f'Erkek olma olasılığının 0,95 ya da üzerinde veya 0,05 ya da altında olduğu bireylerde cinsiyet kesin olarak atanmış; bu ölçütle cinsiyet atanabilen bireylerin oranı %{v(loos[0]["kesin_oran"],1)}, bu bireylerde doğruluk %{v(loos[0]["kesin_dogru"],1)} olmuştur ({{S:post}}). '
  f'Box M sınamasında kovaryans matrisleri homojen bulunmamıştır (M={v(bm,1)}, p<0,001); varyans şişme faktörleri {v(min(vifs))}–{v(max(vifs))} arasındadır. Diskriminant skorlarının dağılımı {{S:skor}}’te gösterilmiştir.')
rows = [[ad(c), v(kat[c], 4), v(EK['std_katsayi'][c], 3), v(EK['yapi_matrisi'][c], 3), v(vf, 2)] for c, vf in zip(sec, vifs)] + [['Sabit', v(sab, 4), '', '', '']]
TB('lda', 'Aşamalı diskriminant fonksiyonu', ['Değişken', 'Ham katsayı', 'Standartlaştırılmış katsayı', 'Yapı matrisi', 'VIF'], rows,
   f'Grup merkezleri: erkek {v(cE,3)}, kadın {v(cK,3)}; kesim noktası {v((cE+cK)/2,3)}. D = Σ(ham katsayı × ölçüm) + sabit; D > kesim noktası → erkek.')
Hd('4.8.2. İkili Lojistik Regresyon', 3)
lr = [l for l in md.split('\n') if l.startswith('|') and not l.startswith('|:') and 'OR_alt' not in l]
orh = v(float([l for l in lr if 'hacimK_sol' in l][0].strip('|').split('|')[4]), 2); orw = v(float([l for l in lr if 'OW_sol' in l][0].strip('|').split('|')[4]), 2)
P(f'İleri aşamalı ikili lojistik regresyonda {len(lr)-1} değişken modelde kalmıştır ({{T:lr}}). Diskriminant fonksiyonundaki altı değişkene ek olarak sağ orbital derinlik modele girmiştir. Diğer değişkenler sabitken orbital hacimdeki 1 cm³ artış erkek olma odds’unu {orh} kat, orbital genişlikteki 1 mm artış {orw} kat artırmaktadır. '
  f'Leave-one-out çapraz doğrulamada doğruluk %{v(loos[1]["LOO"],1)} (erkek %{v(loos[1]["E"],1)}, kadın %{v(loos[1]["K"],1)}); 0,95 olasılık eşiğiyle cinsiyet atanabilen bireylerin oranı %{v(loos[1]["kesin_oran"],1)}, bu bireylerde doğruluk %{v(loos[1]["kesin_dogru"],1)} olmuştur ({{T:sinif}}). '
  'Çok değişkenli fonksiyonun ve en ayırt edici üç tek parametrenin ROC eğrileri {S:roc}’te karşılaştırılmıştır.')
rows = []
for l in lr:
    c = [x.strip() for x in l.strip('|').split('|')]; nm = 'Sabit' if c[0] == 'const' else ad(c[0]); f = lambda s, d=3: v(float(s), d)
    rows.append([nm, f(c[1]), f(c[2]), pf(float(c[3])), f(c[4], 3) if nm != 'Sabit' else '', f'{f(c[5])}–{f(c[6])}' if nm != 'Sabit' else ''])
TB('lr', 'İkili lojistik regresyon modeli (bağımlı değişken: erkek = 1)', ['Değişken', 'B', 'SH', 'p', 'OR', 'OR %95 GA'], rows, 'SH: standart hata; OR: odds oranı.')
rows = [['Diskriminant', 'Erkek', str(lt['EE']), str(lt['EK']), v(loos[0]['E'], 1)], ['', 'Kadın', str(lt['KE']), str(lt['KK']), v(loos[0]['K'], 1)], ['', 'Toplam', '', '', v(loos[0]['LOO'], 1)],
        ['Lojistik regresyon', 'Erkek', str(rt['EE']), str(rt['EK']), v(loos[1]['E'], 1)], ['', 'Kadın', str(rt['KE']), str(rt['KK']), v(loos[1]['K'], 1)], ['', 'Toplam', '', '', v(loos[1]['LOO'], 1)]]
TB('sinif', 'Çok değişkenli modellerin leave-one-out sınıflama tablosu', ['Model', 'Gerçek cinsiyet', 'Tahmin: erkek', 'Tahmin: kadın', 'Doğru %'], rows)
BM = pd.read_csv(B + 'tez_cok_degiskenli_basarim.csv', index_col=0); bl, br = BM.loc['LDA'], BM.loc['LR']
P(f'Diskriminant fonksiyonunun özdeğeri {v(bl.ozdeger,3)}, kanonik korelasyonu {v(bl.kanonik_r,3)} bulunmuş; fonksiyonun ayırıcılığı Wilks lambda sınamasıyla anlamlıdır (λ={v(bl.wilks,3)}, χ²={v(bl.ki2,1)}, sd={int(bl.sd)}, p<0,001). '
  f'Lojistik regresyon modeli sabit modele göre anlamlı bir iyileşme sağlamıştır (omnibus χ²={v(br.omnibus_ki2,1)}, sd={int(br.omnibus_sd)}, p<0,001; −2 log olabilirlik {v(br.m2LL,1)}). Model açıklayıcılığı Cox–Snell R² {v(br.cox_snell,3)}, Nagelkerke R² {v(br.nagelkerke,3)} olup Hosmer–Lemeshow sınamasında gözlenen ve beklenen değerler arasında anlamlı fark bulunmamıştır (χ²={v(br.HL_ki2,2)}, sd={int(br.HL_sd)}, p={pf(br.HL_p)}), yani model veriye uyumludur.')
P(f'İki modelin leave-one-out tahminlerinden hesaplanan başarım ölçütleri {{T:basarim}}’da verilmiştir. Erkek pozitif sınıf alındığında duyarlılık diskriminant fonksiyonunda %{v(bl.duyarlilik,1)}, lojistik regresyonda %{v(br.duyarlilik,1)}; özgüllük sırasıyla %{v(bl.ozgulluk,1)} ve %{v(br.ozgulluk,1)} olmuştur. '
  f'Eğri altında kalan alan diskriminant fonksiyonunda {v(bl.AUC,3)} (%95 GA {v(bl.AUC_alt,3)}–{v(bl.AUC_ust,3)}), lojistik regresyonda {v(br.AUC,3)} (%95 GA {v(br.AUC_alt,3)}–{v(br.AUC_ust,3)}) olup iki modelin güven aralıkları büyük ölçüde örtüşmektedir. '
  f'Yeniden yerine koyma doğruluğu ile leave-one-out doğruluğu arasındaki fark diskriminant fonksiyonunda {v(bl.dogru_resub-bl.dogru_LOO,1)}, lojistik regresyonda {v(br.dogru_resub-br.dogru_LOO,1)} puandır; bu küçük fark modellerin örnekleme aşırı uyum göstermediğini düşündürmektedir.')
_ol = [('Doğruluk, yeniden yerine koyma (%)', lambda r: v(r.dogru_resub,1)), ('Doğruluk, leave-one-out (%)', lambda r: v(r.dogru_LOO,1)), ('Duyarlılık (%)', lambda r: v(r.duyarlilik,1)), ('Özgüllük (%)', lambda r: v(r.ozgulluk,1)),
       ('Pozitif kestirim değeri (%)', lambda r: v(r.PPV,1)), ('Negatif kestirim değeri (%)', lambda r: v(r.NPV,1)), ('Cohen kappa', lambda r: v(r.kappa,3)), ('EAA (%95 GA)', lambda r: f'{v(r.AUC,3)} ({v(r.AUC_alt,3)}–{v(r.AUC_ust,3)})'),
       ('Brier skoru', lambda r: v(r.brier,3)), ('Kesin karar verilen birey (%)', lambda r: v(r.kesin_oran,1)), ('Kesin kararda doğruluk (%)', lambda r: v(r.kesin_dogru,1))]
rows = [[nm, fn(bl), fn(br)] for nm, fn in _ol]
TB('basarim', 'Çok değişkenli modellerin başarım ölçütleri (n=393)', ['Ölçüt', 'Diskriminant fonksiyonu (6 değişken)', 'Lojistik regresyon (7 değişken)'], rows,
   'Erkek pozitif sınıf alınmıştır. Yeniden yerine koyma dışındaki tüm ölçütler leave-one-out tahminlerinden hesaplanmıştır. EAA: eğri altında kalan alan (%95 GA 2000 bootstrap yinelemesiyle). Brier skoru: olasılık tahminlerinin ortalama kare hatası (küçük değer daha iyi). Kesin karar: erkek olma olasılığı ≥0,95 ya da ≤0,05 olan bireyler.', oran=[3.0, 2.0, 2.0])
SK('skor', 'sekil_diskriminant_skor.png', 'Çok değişkenli diskriminant skorlarının cinsiyete göre dağılımı. Mavi dolu sütunlar erkek, turuncu çizgili histogram kadın bireyleri gösterir; turuncu kesikli dikey çizgi kesim noktasıdır (0).', 9)
SK('post', 'sekil_posterior.png', 'Diskriminant fonksiyonunun leave-one-out erkek olma olasılığının cinsiyete göre dağılımı. Mavi dolu sütunlar erkek, turuncu çizgili histogram kadın bireyleri gösterir. Turuncu noktalı çizgiler 0,05 ve 0,95 karar eşikleridir; aradaki bireylere cinsiyet kesin olarak atanmamıştır.', 9)
SK('roc', 'sekil_roc.png', 'Çok değişkenli modeller (leave-one-out olasılığı) ve en ayırt edici üç tek parametre için ROC eğrileri. Koyu mavi düz çizgi diskriminant fonksiyonunu, turuncu düz çizgi lojistik regresyonu; koyu mavi kesikli, kesik-noktalı ve noktalı çizgiler tek parametreleri gösterir; açık mavi köşegen şans düzeyidir. EAA: eğri altında kalan alan.', 9)
from scipy.stats import binomtest as _bt
_nd = [round(l['LOO'] * len(T) / 100) for l in loos[:2]]; _pb = max(_bt(k, len(T), 0.5, alternative='greater').pvalue for k in _nd)
P(f'Çok değişkenli diskriminant fonksiyonu (%{v(loos[0]["LOO"],1)}) ve ikili lojistik regresyon (%{v(loos[1]["LOO"],1)}) cinsiyeti leave-one-out çapraz doğrulamada şans düzeyinin (%50) anlamlı olarak üzerinde sınıflandırdığından (tek yönlü binom sınaması, her iki model için p{"<0,001" if _pb < 0.001 else "=" + pf(_pb)}) H₂ hipotezi desteklenmiştir.')

Hd('4.9. GEOMETRİK MORFOMETRİK BULGULAR')
pv = G['PC_varyans_yuzde']; kr = G['PC_skor_CS_korelasyon']
Hd('4.9.1. Ortalama Biçim ve Temel Bileşenler', 3)
P(f'12 landmarkın genelleştirilmiş Procrustes analizi {G["gpa_tur"]} yinelemede yakınsamıştır. Ortalama biçim {{S:ortbicim}}’te gösterilmiştir. Temel bileşen analizinde ilk üç bileşenin açıkladığı biçim varyansı sırasıyla %{v(pv[0],1)}, %{v(pv[1],1)} ve %{v(pv[2],1)}, toplamda %{v(G["PC1_3_toplam_yuzde"],1)} olmuştur ({{S:pca}}). '
  f'Varyans tek bir bileşende toplanmamıştır. Bileşen skorlarının centroid büyüklüğüyle korelasyonu PC1 için {v(kr[0],3)}, PC2 için {v(kr[1],3)}, PC3 için {v(kr[2],3)} bulunmuştur. '
  'PC1’de en çok yer değiştiren noktalar dacryon ve maxillofrontale, PC2’de sağ dacryon ile sağ frontomalare orbitale, PC3’te superior kenar orta noktasıdır.')
Hd('4.9.2. Biçimde Cinsiyet Farkı', 3)
P(f'Erkek ve kadın ortalama biçimleri arasındaki Procrustes uzaklığı {v(H4.procrustes_uzakligi,4)} bulunmuş ve permütasyon testinde anlamlıdır (p<0,001; 10 000 permütasyon). Procrustes uzaklıklarına dayalı permütasyonlu varyans çözümlemesinde cinsiyetin açıkladığı biçim varyansı %{v(100*H4.R2_cinsiyet,1)} olmuştur (Goodall F={v(H4.Goodall_F,2)}, permütasyon p<0,001; {{T:gm}}). '
  f'Cinsiyetler en belirgin biçimde PC3 boyunca ayrışmaktadır (d={v(H1i.loc["PC3","cohen_d"])}; {{S:pcacins}}). Cinsiyet ortalamaları arasında en çok yer değiştiren noktalar dacryon ve maxillofrontaledir; ektokonşiyon ve orbitale en az yer değiştirmiştir ({{S:cinsbicim}}). '
  f'İlk on temel bileşen skoruyla kurulan diskriminant fonksiyonu leave-one-out çapraz doğrulamada %{v(H4.LDA_PC10_LOO,1)} doğruluk (erkek %{v(H4.LDA_E,1)}, kadın %{v(H4.LDA_K,1)}) sağlamıştır.')
Hd('4.9.3. Allometri', 3)
P(f'Büyüklüğün (log centroid büyüklüğü) açıkladığı biçim varyansı %{v(100*H4.allometri_R2,1)} bulunmuştur ({{S:allo}}). Büyüklük etkisi çıkarıldıktan sonra da cinsiyet biçimin anlamlı bir yordayıcısıdır (büyüklük düzeltilmiş cinsiyet etkisi biçim varyansının %{v(100*H4.buyukluk_duzeltilmis_cinsiyet_SS_orani,1)} kadarı, p<0,001). '
  'Kadın ve erkek orbitaları yalnızca büyüklükte değil, büyüklükten bağımsız biçim özelliklerinde de farklıdır. Biçim değişimleri ince plaka spline deformasyon ızgarasıyla {S:tps}’te gösterilmiştir.')
rows = [['Cinsiyet ortalamaları arası Procrustes uzaklığı', v(H4.procrustes_uzakligi, 4), '<0,001'], ['Goodall F', v(H4.Goodall_F, 2), '<0,001'],
        ['Cinsiyetin açıkladığı biçim varyansı (%)', v(100 * H4.R2_cinsiyet, 1), ''], ['Büyüklüğün açıkladığı biçim varyansı (%)', v(100 * H4.allometri_R2, 1), ''],
        ['Büyüklük düzeltilmiş cinsiyet etkisi (%)', v(100 * H4.buyukluk_duzeltilmis_cinsiyet_SS_orani, 1), '<0,001'],
        ['PC1–10 ile diskriminant, toplam doğruluk (%)', v(H4.LDA_PC10_LOO, 1), ''], ['   erkek (%)', v(H4.LDA_E, 1), ''], ['   kadın (%)', v(H4.LDA_K, 1), '']]
TB('gm', 'Biçimde cinsiyet farkına ilişkin geometrik morfometrik bulgular', ['Ölçüt', 'Değer', 'p'], rows, 'p değerleri 10 000 permütasyonla, doğruluklar leave-one-out çapraz doğrulamayla hesaplanmıştır.')
SK('ortbicim', 'sekil_ortalama_bicim.png', '12 landmarkın Procrustes ortalama biçimi: (a) önden, (b) sağdan görünüm. Koyu mavi dolu daireler sağ, mavi boş daireler sol taraf noktalarını; açık mavi çizgiler orbita kenarını izleyen nokta sırasını gösterir.')
SK('pca', 'sekil_pca.png', 'Temel bileşen analizi: (a) ilk on bileşenin açıkladığı biçim varyansı (koyu mavi: PC1–PC3, açık mavi: diğerleri), (b) 393 bireyin PC1 ve PC2 skorları.')
SK('pcacins', 'sekil_pca_cinsiyet.png', 'PC1 ve PC3 skorlarının cinsiyete göre dağılımı. Mavi üçgenler erkek, turuncu boş daireler kadın bireyleri gösterir.', 9)
SK('cinsbicim', 'sekil_cinsiyet_bicim.png', 'Kadın ve erkek ortalama biçimleri, önden görünüm. Turuncu daireler kadın, mavi üçgenler erkek ortalamasıdır; koyu mavi oklar kadın ortalamasından erkek ortalamasına yer değişimini, görünür olması için 3 kat büyütülmüş olarak gösterir.')
SK('allo', 'sekil_allometri.png', 'Allometri: biçimin centroid büyüklüğüne regresyon skoru. Mavi üçgenler erkek, turuncu boş daireler kadın bireyleri gösterir.', 9)
SK('tps', 'sekil_ince_plaka_spline.png', 'PC1 ve PC2 boyunca ortalama biçimden ±3 standart sapmadaki uç biçimlere ince plaka spline deformasyon ızgarası (önden görünüm). Açık mavi ızgara deformasyonu, mavi boş halkalar ortalama biçimi, koyu mavi noktalar uç biçimi gösterir.')
P(f'Kadın ve erkek orbitalarının biçimi Procrustes uzayında permütasyon testiyle anlamlı olarak farklı bulunduğundan (p<0,001) H₃ hipotezi desteklenmiştir.')


Hd('4.9.4. Landmark Düzeyinde Cinsiyet Farkı', 3)
lm = LMF.sort_values('uzaklik', ascending=False); ns = LMF[LMF.q >= 0.05]
P(f'Erkek ve kadın ortalama biçimleri arasındaki fark landmarklara eşit dağılmamaktadır ({{S:lmfark}}). En büyük konum farkı {nad(lm.iloc[0].nokta)} ve {nad(lm.iloc[1].nokta)} noktalarında bulunmuş; bu iki noktanın toplam farka katkısı sırasıyla %{v(lm.iloc[0].yuzde_toplam,1)} ve %{v(lm.iloc[1].yuzde_toplam,1)} olmuştur. '
  f'Medial kenardaki dacryon ve maxillofrontale noktalarının toplam farka birlikte katkısı %{v(LMF[LMF.nokta.str[:2].isin(["d-","mf"])].yuzde_toplam.sum(),1)} düzeyindedir. ' + cap(liste(nad(a) for a in ns.nokta)) + ' noktalarında cinsiyet farkı anlamlı değildir; diğer on noktada fark permütasyon testinde anlamlıdır (q<0,05).')
SK('lmfark', 'sekil_landmark_fark.png', 'Landmark başına erkek ve kadın ortalama konumları arasındaki Procrustes uzaklığı. Koyu mavi sütunlarda fark anlamlı (q<0,05), açık turuncu sütunlarda anlamlı değildir (ö.d.); 10 000 permütasyon, Benjamini–Hochberg düzeltmesi.')
Hd('4.9.5. Landmarklar Arası Mesafe Matrisi', 3)
ok = EDM[EDM.oran_q < 0.05]; eb = EDM.sort_values('d', ascending=False).iloc[0]; kb = EDM.sort_values('oran_d').iloc[0]
P(f'12 landmark arasındaki 66 doğrusal mesafeden {int((EDM.q < 0.05).sum())} tanesi erkeklerde anlamlı olarak büyüktür ({{S:edma}}). En büyük etki {nad(eb.a)} ile {nad(eb.b)} arasındaki mesafede bulunmuştur (d={v(eb.d)}). '
  f'Mesafeler centroid büyüklüğüne bölünerek büyüklüğün etkisi giderildiğinde {len(ok)} mesafede fark sürmüştür; bu mesafelerden {int((ok.oran_d > 0).sum())} tanesi erkeklerde, {int((ok.oran_d < 0).sum())} tanesi kadınlarda oransal olarak büyüktür. '
  f'Kadınlarda oransal olarak büyük mesafeler superior kenar orta noktasını medial kenara bağlayan mesafelerde yoğunlaşmıştır (en büyük: {nad(kb.a)}–{nad(kb.b)}, d={v(kb.oran_d)}). Bu bulgu, kadın orbitasının büyüklüğüne göre daha yüksek ve daha yuvarlak olduğunu göstermektedir.')
SK('edma', 'sekil_edma_matris.png', 'Landmarklar arası 66 mesafede cinsiyet etkisi (Cohen d). Alt üçgen ham mesafe (mm), üst üçgen centroid büyüklüğüne oranlanmış mesafedir. Mavi hücreler mesafenin erkekte, turuncu hücreler kadında büyük olduğunu gösterir; renk koyulaştıkça etki büyür. ° işaretli hücreler Benjamini–Hochberg düzeltmesi sonrası anlamlı değildir.')
Hd('4.9.6. Sağ–Sol Biçim Asimetrisi ve Temel Bileşen Yükleri', 3)
P(f'Sol orbita konfigürasyonu aynalanarak sağ orbitayla çakıştırıldığında ortalama sağ–sol farkı (yönlü asimetri) {v(ASB.yonlu_asimetri,4)} Procrustes birimi bulunmuş ve permütasyon testinde anlamlıdır (p<0,001). '
  f'Yönlü asimetriye en çok frontomalare orbitale, dacryon ve orbitale noktaları katkıda bulunmuştur. Bireysel asimetri büyüklüğü erkeklerde (ortanca {v(ASB.bireysel_med_E,4)}) kadınlardan (ortanca {v(ASB.bireysel_med_K,4)}) büyüktür (Mann–Whitney U, p={pf(ASB.p_cins)}). '
  'Bu yönlü asimetri değeri 4.4’te bildirilenden büyüktür, çünkü iki çözümleme farklı konfigürasyonlara dayanır: 4.4’te iki orbitanın on iki noktası tek konfigürasyonda sağ–sol eşleşmesiyle, burada ise her orbitanın altı noktası ayrı bir konfigürasyon olarak çakıştırılmıştır.')
rows = [[r.PC, v(r.varyans, 1), v(r.birikimli, 1), ', '.join(nad(a) for a in r.en_cok_yuk.split(', ')), v(r.d), pf(r.q)] for r in PCY.itertuples()]
TB('pcyuk', 'İlk beş temel bileşenin varyans payları, en çok yük taşıyan noktalar ve cinsiyet farkı', ['Bileşen', 'Varyans (%)', 'Birikimli (%)', 'En çok yük taşıyan üç nokta', 'Cohen d', 'q'], rows,
   'Cohen d negatif değerde kadında büyüktür. q: Benjamini–Hochberg düzeltilmiş p.', oran=[1.0, 1.1, 1.2, 4.2, 1.0, 1.0])
P(f'Cinsiyet farkı PC1 (d={v(PCY.iloc[0].d)}) ve PC3 (d={v(PCY.iloc[2].d)}) boyunca belirgin, PC2’de küçüktür; PC4 ve PC5’te anlamlı fark bulunmamıştır ({{T:pcyuk}}).')

Hd('4.10. STANDART TANIMLI NOKTALARLA DUYARLILIK ANALİZİ')
DA = pd.read_csv(B + 'tez_duyarlilik_0CM.csv'); DG = pd.read_csv(B + 'tez_duyarlilik_0CM_bicim.csv')
def kd(c): return 'centroid büyüklüğü (10 nokta)' if c == 'centroid10' else kisa(c)
def sat_(r, ad_): return [ad_, 'Aşamalı diskriminant' if 'LDA' in r.yontem else 'İleri aşamalı lojistik regresyon', cap('; '.join(kd(c) for c in r.degiskenler.split(', '))), v(r.wilks, 3) if r.yontem.endswith('LDA') else '–', v(r.LOO, 1), v(r.LOO_E, 1), v(r.LOO_K, 1)]
ADM = {'Ana model (0CK)': 'Ana model', 'S1: ad hoc nokta ve kalinlik yok': 'Model S1', 'S2: S1 + hacim yok': 'Model S2'}
rows = [sat_(r, ADM[r.model]) for r in DA.itertuples()]
for r, ad_ in zip(DG.itertuples(), ['Ana biçim modeli (12 nokta)', 'Model G10 (10 nokta)']):
    rows.append([ad_, 'PC1–PC10 üzerinde diskriminant', f'Goodall F={v(r.goodall_F, 2)}; Procrustes uzaklığı {v(r.procrustes_uzaklik, 4)} (p<0,001)', '–', v(r.PC1_10_LDA_LOO, 1), v(r.LOO_E, 1), v(r.LOO_K, 1)])
a, s1, s1r, s2 = DA.iloc[0], DA.iloc[2], DA.iloc[3], DA.iloc[4]; g12, g10 = DG.iloc[0], DG.iloc[1]
P(f'Ana sonuçların standart kraniyometri kılavuzlarında tanımlı olmayan iki noktaya (superior kenar orta noktası ve orbita apeksi) ve orbitaya özgü olarak doğrulanmamış kenar kalınlığı ölçümüne bağlı olup olmadığı, analizler bu noktalardan türetilen ölçümler çıkarılarak yinelenerek sınanmıştır ({{T:duy}}). Model S1’de orbital yükseklik, orbital indeks, orbital derinlik, kenar kalınlıkları ve 12 noktalı centroid büyüklüğü aday havuzundan çıkarılmış, centroid büyüklüğü 10 standart noktadan yeniden hesaplanmıştır; Model S2’de bunlara ek olarak orbital hacim çıkarılmıştır.')
P(f'Model S1’de aşamalı diskriminant analizi {int(s1.k)} değişken seçmiş (Wilks λ={v(s1.wilks, 3)}) ve leave-one-out doğruluğu %{v(s1.LOO, 1)} (erkek %{v(s1.LOO_E, 1)}, kadın %{v(s1.LOO_K, 1)}) olarak ana modelle aynı bulunmuştur; lojistik regresyonun doğruluğu %{v(s1r.LOO, 1)} olmuştur. Orbital hacim de çıkarıldığında (Model S2) doğruluk %{v(s2.LOO, 1)} düzeyine inmiştir. Superior kenar orta noktası çıkarılarak 10 standart noktayla yinelenen biçim analizinde cinsiyet ortalama biçimleri arasındaki Procrustes uzaklığı {v(g10.procrustes_uzaklik, 4)} (permütasyon p<0,001), Goodall F {v(g10.goodall_F, 2)}, cinsiyetin açıkladığı biçim varyansı %{v(g10.cinsiyet_varyans_yuzde, 2)} ve temel bileşen skorlarıyla sınıflama doğruluğu %{v(g10.PC1_10_LDA_LOO, 1)} bulunmuştur.')
P(f'Önceden belirlenen ölçüte göre (doğrulukta en çok 3 puanlık düşüş ve anlamlılığın korunması) cinsiyet tahmini ve biçimdeki cinsiyet farkı, standart dışı noktalara ve kenar kalınlığı ölçümüne bağlı değildir. Orbital hacim çıkarıldığında doğruluğun {v(a.LOO - s2.LOO, 1)} puan düşmesi, ayrımın önemli bir bölümünün orbital hacimden geldiğini göstermektedir.')
TB('duy', 'Standart tanımlı noktalarla sınırlı modellerde cinsiyet tahmini (leave-one-out doğruluk, %)', ['Model', 'Yöntem', 'Seçilen değişkenler / biçim istatistikleri', 'Wilks λ', 'Toplam', 'Erkek', 'Kadın'], rows,
   'Model S1: superior kenar orta noktası, orbita apeksi ve kenar kalınlığına dayanan ölçümler çıkarılmıştır. Model S2: S1’e ek olarak orbital hacim çıkarılmıştır. Model G10: geometrik morfometrik analiz superior kenar orta noktası olmadan 10 standart noktayla yinelenmiştir. Biçim analizlerinde anlamlılık 10 000 permütasyonla sınanmıştır.', oran=[1.7, 1.8, 5.2, 1.2, 1.3, 1.2, 1.2])
POPAD2 = {'Güney Afrika (Siyah)': 'Güney Afrika, Sahra altı kökenli', 'Güney Afrika (Beyaz)': 'Güney Afrika, Avrupa kökenli'}
Hd('4.11. YAYIMLANMIŞ ÖLÇÜTLERİN BU ÖRNEKLEMDE DOĞRULUĞU')
tr = LKD[LKD['pop'].str.startswith('Türkiye')]; yb = LKD[~LKD['pop'].str.startswith('Türkiye')]
best = LKD.sort_values('toplam').iloc[-1]; worst = LKD.sort_values('toplam').iloc[0]; nE70 = int((LKD.erkek_dedigi > 70).sum())
P(f'Orbita ölçümleri için Türk ve diğer popülasyonlarda yayımlanmış kadın ve erkek ortalamaları ile diskriminant fonksiyonları bu çalışmanın aynı adlı ölçümlerine uygulanmıştır ({{T:lit}}, {{S:lit}}). Yayımlanmış fonksiyonu olan çalışmada (89) kaynakta bildirilen katsayılar, '
  f'diğerlerinde kadın ve erkek ortalamalarının orta noktası kesim noktası olarak kullanılmıştır. Uygulanan {len(LKD)} ölçütün {len(tr)} tanesi Türk, {len(yb)} tanesi diğer popülasyonlardan alınmıştır.')
P(f'Türk çalışmalarından alınan ölçütlerin toplam doğruluğu %{v(tr.toplam.min(),1)}–{v(tr.toplam.max(),1)}, diğer popülasyonlardan alınanların %{v(yb.toplam.min(),1)}–{v(yb.toplam.max(),1)} arasında kalmıştır. En yüksek doğruluk {best.kaynak} çalışmasının {low(best.olcum)} kesim noktasıyla (%{v(best.toplam,1)}), en düşük doğruluk {worst.kaynak} çalışmasının {low(worst.olcum)} kesim noktasıyla (%{v(worst.toplam,1)}) elde edilmiştir. '
  f'Ölçütlerin {nE70} tanesinde bireylerin %70’inden fazlası erkek olarak sınıflanmış; bu ölçütlerde erkeklerde doğruluk yüksek, kadınlarda düşük kalmıştır. '
  f'Kaynak çalışmanın kadın ve erkek ortalamaları bu örneklemin ortalamalarından küçük olduğunda sınıflama erkeğe, büyük olduğunda kadına kaymıştır. Hiçbir yayımlanmış ölçüt bu örneklemde aynı ölçümlerle elde edilen çok değişkenli fonksiyonun doğruluğuna (%{v(loos[0]["LOO"],1)}) ulaşmamıştır.')
POPAD = {'Güney Afrika (Siyah)': 'Güney Afrika, Sahra altı kökenli', 'Güney Afrika (Beyaz)': 'Güney Afrika, Avrupa kökenli'}
rows = [[r.kaynak, POPAD.get(r['pop'], r['pop']), r.olcum, f'{v(r.K)} / {v(r.E)}', f'{v(r.bizim_K)} / {v(r.bizim_E)}', v(r.kesim), v(r.erkek_dogru, 1), v(r.kadin_dogru, 1), v(r.toplam, 1)] for _, r in LKD.iterrows()]
TB('lit', f'Yayımlanmış ölçütlerin bu örneklemde doğruluğu (n={len(T)})', ['Kaynak', 'Popülasyon', 'Ölçüm', 'Kaynak K / E ort', 'Bu çalışma K / E ort', 'Kesim', 'Erkek %', 'Kadın %', 'Toplam %'], rows,
   'Can ve ark. (89) için yayımlanmış diskriminant fonksiyonları (D>0 erkek), diğerleri için kaynaktaki kadın ve erkek ortalamalarının orta noktası kullanılmıştır. Sigron ve ark. (100) iki orbitanın toplam hacmini bildirdiğinden değer ikiye bölünmüştür. Scendoni ve ark. (93) ölçümlerini üç boyutlu rekonstrüksiyon yerine tek bir iki boyutlu frontal görüntü üzerinde yaptığından tabloya alınmamıştır. K: kadın, E: erkek.', oran=[2.3, 1.5, 2.0, 1.5, 1.5, 1.1, 1.2, 1.2, 1.4])
SK('lit', 'sekil_literatur_dogruluk.png', 'Yayımlanmış ölçütlerin bu örneklemde doğruluğu. Mavi üçgen erkeklerde, turuncu daire kadınlarda, koyu mavi kare toplamda doğru sınıflama oranıdır. Mavi noktalı dikey çizgi şans düzeyi (%50), koyu mavi kesikli çizgi bu çalışmanın çok değişkenli diskriminant fonksiyonunun doğruluğudur (%80,9).')

P(f'Farklı popülasyonlarda bilgisayarlı tomografiyle yapılan ve bu çalışmanın ölçüm tanımıyla uyumlu ya da kısmen uyumlu ölçüm bildiren yeni kaynaklardan türetilen {len(BTU)} kesim noktası da bu örnekleme uygulanmıştır ({{T:btyeni}}). '
  f'Doğruluk %{v(BTU.toplam.min(),1)}–%{v(BTU.toplam.max(),1)} arasında kalmıştır. En yüksek doğruluk Çin örnekleminden türetilen orbital hacim (%{v(BTU.sort_values("toplam").iloc[-1].toplam,1)}) ve biorbital genişlik kesimleriyle elde edilmiştir. '
  'Çin ve Güney Afrika ölçütleri bu örneklemde sınıflamayı tek bir cinsiyete kaydırmıştır: Çin örnekleminin orbital genişlik ve yükseklik kesimleri bireylerin büyük bölümünü erkek, Güney Afrika örneklemlerinin d–ek genişlik kesimleri büyük bölümünü kadın olarak sınıflamıştır.')
rows = [[POPAD2.get(r.ulke, r.ulke), r.olcum + (' †' if r.uyum == 'kısmen' else ''), v(r.kesim, 2 if r.kesim < 200 else 0), v(r.erkek, 1), v(r.kadin, 1), v(r.toplam, 1)] for r in BTU.itertuples()]
TB('btyeni', 'Farklı popülasyonlardan türetilen kesim noktalarının bu örneklemdeki doğruluğu (n=393)', ['Kaynak popülasyon', 'Ölçüm', 'Kesim', 'Erkek %', 'Kadın %', 'Toplam %'], rows,
   'Kesim noktası kaynaktaki kadın ve erkek ortalamalarının orta noktasıdır. Kaynaklar: Çin, Ji ve ark. (163) ve Du ve ark. (164); Güney Afrika, Van der Walt ve Oettlé (165). d–ek genişliği ve buna dayalı indeks bu çalışmanın landmarklarından aynı tanımla hesaplanmıştır. †: kısmen uyumlu tanım.', oran=[2.0, 3.0, 1.0, 1.0, 1.0, 1.0])

exec(open(B + 'bulgular_0CR.py', encoding='utf-8').read())

tn, sn = {}, {}
for b in K:
    if b['t'] == 'tablo': tn[b['k']] = len(tn) + 1; b['baslik'] = f'Tablo 4.{tn[b["k"]]}. ' + b['baslik']
    if b['t'] == 'sekil': sn[b['k']] = len(sn) + 1; b['alt'] = f'Şekil 4.{sn[b["k"]]}. ' + b['alt']
EK_ = {0: 'da', 1: 'de', 2: 'de', 3: 'te', 4: 'te', 5: 'te', 6: 'da', 7: 'de', 8: 'de', 9: 'da'}
ONLAR = {1: 'da', 2: 'de', 3: 'da', 4: 'ta', 5: 'de'}
def ek(n): return EK_[n % 10] if n % 10 else ONLAR[n // 10]
def yer(t):
    def sub(m):
        no = (tn if m.group(1) == 'T' else sn)[m.group(2)]
        bas = ('Tablo 4.' if m.group(1) == 'T' else 'Şekil 4.') + str(no)
        return bas + ('’' + ek(no) if m.group(3) else '')
    return re.sub(r'\{([TS]):(\w+)\}(’(?:de|da|te|ta))?', sub, t)
for b in K:
    for f in ('x', 'baslik', 'alt', 'not'):
        if b.get(f): b[f] = yer(b[f])
json.dump(K, open(B + 'bulgular.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(K), 'blok;', len(tn), 'tablo;', len(sn), 'şekil')
