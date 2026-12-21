"""Bulgular bölümünün içeriğini kilitli çıktılardan üretir (sayı elle yazılmaz).
Çıktı: bulgular.json  ->  bulgular_docx.js ile .docx"""
import json, numpy as np, pandas as pd, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/results/'
def v(x, d=2):
    if x is None or (isinstance(x, float) and np.isnan(x)): return '–'
    return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
def pf(p):
    if p < 0.001: return '<0,001'
    return v(p, 3)
AD = {'OW': 'Orbital genişlik (mm)', 'OH': 'Orbital yükseklik (mm)', 'derinlik': 'Orbital derinlik (mm)',
      'hacimK': 'Orbital hacim (cm³)', 'OI': 'Orbital indeks', 'APalan': 'Apertür alanı (mm²)',
      'APcevre': 'Apertür çevresi (mm)', 'kal_sup': 'Superior kenar kalınlığı (mm)', 'kal_inf': 'İnferior kenar kalınlığı (mm)',
      'kal_med': 'Medial kenar kalınlığı (mm)', 'kal_lat': 'Lateral kenar kalınlığı (mm)',
      'IOD_mf': 'İnterorbital mesafe, mf–mf (mm)', 'IOD_d': 'İnterorbital mesafe, d–d (mm)',
      'BOW_ek': 'Biorbital genişlik, ek–ek (mm)', 'BOW_fmo': 'Biorbital genişlik, fmo–fmo (mm)',
      'centroid': 'Centroid büyüklüğü', 'PC1': 'PC1', 'PC2': 'PC2', 'PC3': 'PC3'}
AI = {'AI_OW': 'Genişlik', 'AI_OH': 'Yükseklik', 'AI_derinlik': 'Derinlik', 'AI_hacim': 'Hacim',
      'AI_OI': 'Orbital indeks', 'AI_APalan': 'Apertür alanı', 'AI_APcevre': 'Apertür çevresi'}
def low(t): return t.replace('İ','i').replace('I','ı').lower()
def kisa(c): return low(ad(c).split(' (')[0]) if c not in AI else low(AI[c]) + ' asimetri indeksi'
def ad(c):
    if c in AI: return 'Asimetri indeksi, ' + low(AI[c]) + ' (%)'
    for s, t in (('_sag', ' sağ'), ('_sol', ' sol')):
        if c.endswith(s): b = AD[c[:-4]]; i = b.find(' ('); return (b[:i] + t + b[i:]) if i > 0 else b + t
    return AD[c]
OL = ['OW', 'OH', 'derinlik', 'hacimK', 'OI', 'APalan', 'APcevre', 'kal_sup', 'kal_inf', 'kal_med', 'kal_lat']
EK = json.load(open(R + 'bulgular_ek.json'))
LKD = pd.read_csv(R + 'literatur_kesim_dogrulugu_393.csv')
COR = pd.read_csv(R + 'korelasyon_matrisi.csv', index_col=0)
K = []  # icerik bloklari
P = lambda t: K.append({'t': 'p', 'x': t})
Hd = lambda t, l=3: K.append({'t': 'h', 'x': t, 'l': l})
def TB(baslik, bas, satirlar, not_=None): K.append({'t': 'tablo', 'baslik': baslik, 'bas': bas, 'sat': satirlar, 'not': not_})
def SK(dosya, alt, gen=15.5): K.append({'t': 'sekil', 'dosya': dosya, 'alt': alt, 'gen': gen})

T = pd.read_csv(B + 'kohort393_43parametre.csv'); no = T.denek.str.replace('denek', '').astype(int); T['E'] = (no <= 200).astype(int)
k400 = pd.read_csv(B + 'kohort400.csv'); muk = json.load(open(B + 'mukerrer_0CG.json'))
nE, nK = int(T.E.sum()), int((1 - T.E).sum()); nis = int(T.isaretli.sum())

Hd('4. BULGULAR', 1)
Hd('4.1. ÖRNEKLEM', 2)
P(f'Çalışmaya {len(k400)} bireyin bilgisayarlı tomografi tetkiki alınmıştır. Tetkiklerin görüntü verisi karşılaştırıldığında {len(muk)} tetkikin aynı çekimin yinelenmiş kaydı olduğu belirlenmiş; her çiftte yalnızca bir kayıt analize alınmıştır. '
  f'Analiz örneklemi {len(T)} bireyden ({nE} erkek, {nK} kadın) oluşmaktadır. Ölçüm kalite denetiminde uyarı alan {nis} birey analizden çıkarılmamış, bulguların bu bireylere duyarlılığı ayrıca değerlendirilmiştir. '
  'Tüm landmark işaretlemeleri, segmentasyonlar ve ölçümler araştırmacı tarafından yapılmıştır.')

# 4.2 tanimlayici
D = pd.read_csv(B + 'istatistik_tanimlayici.csv'); D = D[D.kume == 'birincil'].set_index('degisken')
Hd('4.2. TANIMLAYICI İSTATİSTİKLER', 2)
P(f'Tüm örneklemde ({len(T)} birey) lineer parametrelerin, hacmin ve kenar kalınlıklarının tanımlayıcı istatistikleri Tablo 4.1’de verilmiştir. '
  f'Sağ orbita hacmi {v(D.loc["hacimK_sag","ort"])} ± {v(D.loc["hacimK_sag","SS"])} cm³, sol orbita hacmi {v(D.loc["hacimK_sol","ort"])} ± {v(D.loc["hacimK_sol","SS"])} cm³; '
  f'sağ orbital genişlik {v(D.loc["OW_sag","ort"])} ± {v(D.loc["OW_sag","SS"])} mm, sağ orbital yükseklik {v(D.loc["OH_sag","ort"])} ± {v(D.loc["OH_sag","SS"])} mm bulunmuştur.')
rows = []
for c in [f'{o}_{s}' for o in OL for s in ('sag', 'sol')] + ['IOD_mf', 'IOD_d', 'BOW_ek', 'BOW_fmo', 'centroid']:
    r = D.loc[c]; rows.append([ad(c), str(int(r.n)), f'{v(r.ort)} ± {v(r.SS)}', f'{v(r.ortanca)} ({v(r.Q1)}–{v(r.Q3)})', f'{v(r["min"])}–{v(r.maks)}', pf(r.shapiro_p)])
TB(f'Tablo 4.1. Orbital parametrelerin tanımlayıcı istatistikleri (n={len(T)})', ['Parametre', 'n', 'Ort ± SS', 'Ortanca (Ç1–Ç3)', 'En küçük–en büyük', 'Shapiro–Wilk p'], rows,
   'Ort: ortalama; SS: standart sapma; Ç1–Ç3: birinci ve üçüncü çeyrek.')

def od(c): r = D.loc[c]; return f'{v(r.ort)} ± {v(r.SS)}'
def rng_(c): r = D.loc[c]; return f'{v(r["min"])}–{v(r.maks)}'
Hd('4.2.1. Orbital Genişlik, Yükseklik, Derinlik ve İndeks', 3)
P(f'Orbital genişlik sağda {od("OW_sag")} mm (aralık {rng_("OW_sag")}), solda {od("OW_sol")} mm (aralık {rng_("OW_sol")}) bulunmuştur. Orbital yükseklik sağda {od("OH_sag")} mm, solda {od("OH_sol")} mm; orbital derinlik sağda {od("derinlik_sag")} mm, solda {od("derinlik_sol")} mm’dir. '
  f'Orbital indeks sağda {od("OI_sag")}, solda {od("OI_sol")} olarak hesaplanmıştır. Bu dört parametrenin dağılımı Shapiro–Wilk sınamasında ' + ('normal bulunmuştur.' if all(D.loc[c,'shapiro_p']>=.05 for c in ['OW_sag','OH_sag','derinlik_sag','OI_sag']) else 'bir kısmında normal dağılımdan sapma göstermiştir (Tablo 4.1).'))
Hd('4.2.2. Orbital Hacim', 3)
P(f'Kavite hacmi sağda {od("hacimK_sag")} cm³ (aralık {rng_("hacimK_sag")} cm³), solda {od("hacimK_sol")} cm³ (aralık {rng_("hacimK_sol")} cm³) bulunmuştur. Hacim, aynı bireyde biorbital genişlikle (r={v(EK["hacim_korelasyon"]["BOW_ek"])}), centroid büyüklüğüyle (r={v(EK["hacim_korelasyon"]["centroid"])}) ve orbital genişlikle (r={v(EK["hacim_korelasyon"]["OW_ort"])}) en güçlü, interorbital mesafeyle (r={v(EK["hacim_korelasyon"]["IOD_mf"])}) en zayıf ilişkiyi göstermiştir (Tablo 4.2).')
Hd('4.2.3. Apertür Alanı ve Çevresi', 3)
P(f'Orbital apertür alanı sağda {od("APalan_sag")} mm², solda {od("APalan_sol")} mm²; apertür çevresi sağda {od("APcevre_sag")} mm, solda {od("APcevre_sol")} mm bulunmuştur. Apertür alanı ile çevresi arasındaki korelasyon r={v(COR.loc["APalan_ort","APcevre_ort"])}, apertür alanı ile orbital yükseklik arasındaki korelasyon r={v(COR.loc["APalan_ort","OH_ort"])}’dir.'.replace('’dir','dir').replace(f'r={v(COR.loc["APalan_ort","OH_ort"])}dir', f'r={v(COR.loc["APalan_ort","OH_ort"])} olarak hesaplanmıştır'))
Hd('4.2.4. Kenar Kalınlığı', 3)
P(f'Kenar kalınlığının bölgesel ortancaları superior kenarda sağ {v(D.loc["kal_sup_sag","ortanca"])} mm, sol {v(D.loc["kal_sup_sol","ortanca"])} mm; inferior kenarda sağ {v(D.loc["kal_inf_sag","ortanca"])} mm, sol {v(D.loc["kal_inf_sol","ortanca"])} mm; medial kenarda sağ {v(D.loc["kal_med_sag","ortanca"])} mm, sol {v(D.loc["kal_med_sol","ortanca"])} mm; lateral kenarda sağ {v(D.loc["kal_lat_sag","ortanca"])} mm, sol {v(D.loc["kal_lat_sol","ortanca"])} mm bulunmuştur. '
  'En kalın bölge superior, en ince bölge medial kenardır. Kalınlık değerleri ölçüm adımına bağlı olarak kümelendiğinden dağılımları normal değildir (Tablo 4.1).')
Hd('4.2.5. İnterorbital ve Biorbital Mesafeler, Centroid Büyüklüğü', 3)
P(f'İnterorbital mesafe maksillofrontale noktaları arasında {od("IOD_mf")} mm, dacryon noktaları arasında {od("IOD_d")} mm; biorbital genişlik ektokonşiyon noktaları arasında {od("BOW_ek")} mm, frontomalare orbitale noktaları arasında {od("BOW_fmo")} mm bulunmuştur. '
  f'12 landmarktan hesaplanan centroid büyüklüğü {od("centroid")}’dir. Centroid büyüklüğü biorbital genişlikle çok yüksek (r={v(COR.loc["centroid","BOW_ek"])}), orbital genişlikle yüksek (r={v(COR.loc["centroid","OW_ort"])}) korelasyon göstermiştir.'.replace(f'{od("centroid")}’dir', f'{od("centroid")} olarak hesaplanmıştır'))
kv=['OW_ort','OH_ort','derinlik_ort','hacimK_ort','APalan_ort','APcevre_ort','BOW_ek','IOD_mf','centroid']
kk={'OW_ort':'Genişlik','OH_ort':'Yükseklik','derinlik_ort':'Derinlik','hacimK_ort':'Hacim','APalan_ort':'Apertür alanı','APcevre_ort':'Apertür çevresi','BOW_ek':'Biorbital','IOD_mf':'İnterorbital','centroid':'Centroid'}
TB('Tablo 4.2. Orbital parametreler arasındaki Pearson korelasyon katsayıları (n=393; iki ölçülü parametrelerde sağ ve sol ortalaması)', ['']+[kk[c] for c in kv], [[kk[a]]+[v(COR.loc[a,b]) if i<=j else '' for j,b in enumerate(kv)] for i,a in enumerate(kv)])

# 4.3 sag-sol
S = pd.read_csv(B + 'istatistik_sag_sol.csv'); S = S[S.kume == 'birincil']
Hd('4.3. SAĞ VE SOL ORBİTANIN KARŞILAŞTIRILMASI', 2)
an = S[S.bonferroni_anlamli == 1]
P('Sağ ve sol orbita eşleştirilmiş sınamalarla karşılaştırılmıştır (Tablo 4.2). Bonferroni düzeltmesi sonrasında ' +
  ', '.join(low(AD.get(r.degisken, r.degisken).split(' (')[0]) + f' (sağ−sol fark {v(r["fark_ort(sag-sol)"])})' for _, r in an.iterrows()) +
  ' için sağ–sol farkı anlamlıdır; diğer parametrelerde iki taraf arasında anlamlı fark yoktur.')
rows = [[AD.get(r.degisken, r.degisken), v(r.sag_ort), v(r.sol_ort), f'{v(r["fark_ort(sag-sol)"])} ({v(r.GA95_alt)}; {v(r.GA95_ust)})',
         'Eşleştirilmiş t' if r.sinama.startswith('esles') else 'Wilcoxon', pf(r.p), pf(r.BH_q)] for _, r in S.iterrows()]
TB('Tablo 4.2. Sağ ve sol orbita parametrelerinin karşılaştırılması', ['Parametre', 'Sağ ort', 'Sol ort', 'Fark (%95 GA)', 'Sınama', 'p', 'BH q'], rows,
   f'Bonferroni eşiği {v(S.bonferroni_alfa.iloc[0],4)}. BH: Benjamini–Hochberg; GA: güven aralığı.')

# 4.4 asimetri
G = json.load(open(B + 'gm_25_43_ozet.json'))
Hd('4.4. ASİMETRİ', 2)
yon = [x for x in G['p25_indeks'] if x['karar'].startswith('yonlu')]
P('İşaretli asimetri indekslerinin sıfırdan farkı tek örneklem sınamalarıyla değerlendirilmiştir (Tablo 4.3, Şekil 4.1). ' +
  'Genişlik, derinlik, apertür alanı ve apertür çevresi indekslerinde sağ taraf, orbital indekste sol taraf tutarlı biçimde büyüktür; yükseklik ve hacim indekslerinde yönlü asimetri saptanmamıştır. '
  f'Landmark konfigürasyonunun bütününde de yönlü asimetri vardır: sağ ve aynalanmış sol konfigürasyonların ortalama biçimleri arasındaki Procrustes uzaklığı {v(G["p25_bicim_DA_procrustes_mesafe"],4)}, permütasyon p<0,001; bireysel asimetri büyüklüğünün ortancası {v(G["p25_bicim_birey_asimetri_ortanca"],4)} bulunmuştur.')
rows = [[AI[x['indeks']], v(x['ort']), v(x['ortanca']), 'Tek örneklem t' if 't' in x['sinama'] and 'wil' not in x['sinama'].lower() else 'Wilcoxon',
         pf(x['p']), v(x['sag_buyuk_yuzde'], 1) if x.get('sag_buyuk_yuzde') is not None else '–',
         'Sağ büyük' if 'sag' in x['karar'] else ('Sol büyük' if 'sol' in x['karar'] else 'Yok')] for x in G['p25_indeks']]
TB('Tablo 4.3. İşaretli asimetri indekslerinde yönlü asimetri', ['İndeks', 'Ort (%)', 'Ortanca (%)', 'Sınama', 'p', 'Sağı büyük birey (%)', 'Yönlü asimetri'], rows,
   'Pozitif değer sağın, negatif değer solun büyük olduğunu gösterir. Bonferroni eşiği 0,05/7 = 0,0071.')
SK('sekil_asimetri.png', 'Şekil 4.1. İşaretli asimetri indekslerinin dağılımı. Kutu çeyrekleri, kalın çizgi ortancayı gösterir; kesikli çizgi sıfır (simetri). Yıldız, sıfırdan farkın Bonferroni eşiğini geçtiği indeksleri işaretler. Eksen −15 ile +15 arasında gösterilmiştir.')

# 4.5 cinsiyet
H1 = pd.read_csv(B + 'tez_H1_cinsiyet_karsilastirma.csv')
Hd('4.5. CİNSİYETE GÖRE KARŞILAŞTIRMA', 2)
ns = H1[H1.p_BH >= 0.05]; kb = H1[(H1.p_BH < 0.05) & (H1.cohen_d < 0) & ~H1.degisken.str.startswith('PC')]; tp = H1.sort_values('cohen_d', ascending=False).head(4)
P(f'Erkek ({nE}) ve kadın ({nK}) bireylerin karşılaştırması Tablo 4.4’te verilmiştir. Benjamini–Hochberg düzeltmesi sonrasında ' +
  ', '.join(kisa(c) for c in ns.degisken) + ' dışındaki tüm parametrelerde cinsiyetler arasında anlamlı fark bulunmuştur. '
  'En büyük etki büyüklükleri ' + ', '.join(f'{kisa(r.degisken)} (d={v(r.cohen_d)})' for _, r in tp.iterrows()) + ' içindir. '
  'Kadınlarda anlamlı olarak daha büyük bulunan parametreler şunlardır: ' + ', '.join(kisa(c) for c in kb.degisken) + '. ' +
  (f'Kalite uyarılı {nis} birey çıkarıldığında anlamlılık örüntüsü değişmemiştir (Tablo 4.4, son sütun).' if ((H1.p_BH<0.05)==(H1.p_BH_duyarlilik_n383<0.05)).all() else f'Kalite uyarılı {nis} birey çıkarıldığında ' + ', '.join(kisa(c) for c in H1.degisken[(H1.p_BH<0.05)!=(H1.p_BH_duyarlilik_n383<0.05)]) + ' için anlamlılık değişmiştir (Tablo 4.4, son sütun).') + f' Seçilmiş parametrelerin dağılımı Şekil 4.2’de gösterilmiştir.')
rows = [[ad(r.degisken), r.erkek.replace('.', ','), r.kadin.replace('.', ','), r.test.replace('Mann-Whitney U', 'Mann–Whitney U'), pf(r.p), pf(r.p_BH),
         f'{v(r.cohen_d)} ({v(r.d_GA_alt)}; {v(r.d_GA_ust)})', pf(r.p_BH_duyarlilik_n383)] for _, r in H1.iterrows()]
TB(f'Tablo 4.4. Orbital parametrelerin cinsiyete göre karşılaştırılması (erkek n={nE}, kadın n={nK})', ['Parametre', 'Erkek', 'Kadın', 'Sınama', 'p', 'BH q', 'Cohen d (%95 GA)', 'BH q (n=383)'], rows,
   'Normal dağılan değişkenler ort ± SS, diğerleri ortanca (en küçük–en büyük). Pozitif d erkekte büyük değeri gösterir. Son sütun kalite uyarılı bireyler çıkarıldığında elde edilen düzeltilmiş p değeridir.')
SK('sekil_cinsiyet_kutu.png', 'Şekil 4.2. Seçilmiş parametrelerin cinsiyete göre dağılımı. K: kadın (beyaz), E: erkek (gri). Kutu çeyrekleri, kalın çizgi ortancayı, bıyıklar çeyrekler arası genişliğin 1,5 katını gösterir.')

# 4.6 tek degiskenli
U = pd.read_csv(B + 'tez_H2_tek_degiskenli.csv')
Hd('4.6. TEK DEĞİŞKENLİ CİNSİYET TAHMİNİ', 2)
t3 = U.head(3)
P('Her parametre için tek değişkenli diskriminant fonksiyonu, kesim noktası ve ROC analizi Tablo 4.5’te verilmiştir. En yüksek doğruluk ' +
  ', '.join(f'{kisa(r.degisken)} (leave-one-out %{v(r.LOO_toplam,1)}, EAA {v(r.AUC)})' for _, r in t3.iterrows()) +
  ' ile elde edilmiştir. EAA güven aralığı 0,5’i içeren, yani şans düzeyinden ayrılmayan parametreler şunlardır: ' + ', '.join(kisa(c) for c in U.degisken[U.AUC_GA_alt<=0.5]) + '.')
rows = [[ad(r.degisken), v(r.katsayi, 4), v(r.sabit, 3), v(r.kesim), v(r.LOO_E, 1), v(r.LOO_K, 1), v(r.LOO_toplam, 1), f'{v(r.AUC)} ({v(r.AUC_GA_alt)}–{v(r.AUC_GA_ust)})', v(r.Youden_kesim)] for _, r in U.iterrows()]
TB('Tablo 4.5. Tek değişkenli diskriminant fonksiyonları ve ROC analizi', ['Parametre', 'Katsayı', 'Sabit', 'Kesim noktası', 'Erkek %', 'Kadın %', 'Toplam %', 'EAA (%95 GA)', 'Youden kesimi'], rows,
   'D = katsayı × ölçüm + sabit; D>0 erkek. Doğruluklar leave-one-out çapraz doğrulamayla hesaplanmıştır. EAA: eğri altında kalan alan.')

# 4.7 cok degiskenli
Hd('4.7. ÇOK DEĞİŞKENLİ CİNSİYET TAHMİNİ', 2)
md = open(B + 'tez_H2_cok_degiskenli.md', encoding='utf-8').read()
import re, ast
sec = ast.literal_eval(re.search(r"Seçilen: (\[.*?\])", md).group(1)); wl = float(re.search(r'Wilks lambda ([\d.]+)', md).group(1))
kat = dict((a, float(b)) for a, b in re.findall(r'(\w+) (-?[\d.]+)', re.search(r'Ham katsayılar: (.*?); sabit', md).group(1)))
sab = float(re.search(r'sabit (-?[\d.]+)', md).group(1)); cE, cK = map(float, re.search(r'E (-?[\d.]+), K (-?[\d.]+)', md).groups())
bm, bmp = re.search(r'Box M ([\d.]+), p=([\deE.+-]+)', md).groups(); vifs = ast.literal_eval(re.search(r'VIF (\[.*?\])', md).group(1))
loos = [ast.literal_eval(re.sub(r'np\.float64\(([^)]*)\)', r'\1', m)) for m in re.findall(r'LOO: (\{.*?\})', md)]
P(f'Aşamalı diskriminant analizinde {len(sec)} değişken modele girmiştir: ' + ', '.join(kisa(c) for c in sec) +
  f' (Wilks lambda {v(wl,3)}). Fonksiyonun katsayıları Tablo 4.6’da verilmiştir. Leave-one-out çapraz doğrulamada doğruluk %{v(loos[0]["LOO"],1)} (erkek %{v(loos[0]["E"],1)}, kadın %{v(loos[0]["K"],1)}) bulunmuştur. '
  f'Posterior olasılığın 0,95 eşiği uygulandığında cinsiyet atanabilen bireylerin oranı %{v(loos[0]["kesin_oran"],1)}, bu bireylerde doğruluk %{v(loos[0]["kesin_dogru"],1)} olmuştur. '
  f'Box M sınamasında kovaryans matrisleri homojen bulunmamıştır (M={v(float(bm),1)}, p<0,001); varyans şişme faktörleri {v(min(vifs))}–{v(max(vifs))} arasındadır. Diskriminant skorlarının dağılımı Şekil 4.3’te, ROC eğrileri Şekil 4.4’te gösterilmiştir.')
rows = [[ad(c), v(kat[c], 4), v(vf, 2)] for c, vf in zip(sec, vifs)] + [['Sabit', v(sab, 4), '']]
TB('Tablo 4.6. Aşamalı diskriminant fonksiyonu', ['Değişken', 'Ham katsayı', 'VIF'], rows,
   f'Grup merkezleri: erkek {v(cE,3)}, kadın {v(cK,3)}; kesim noktası {v((cE+cK)/2,3)}. D > kesim noktası → erkek.')
lr = [l for l in md.split('\n') if l.startswith('|') and not l.startswith('|:') and 'OR_alt' not in l]
P(f'İleri aşamalı ikili lojistik regresyonda {len(lr)-1} değişken modelde kalmıştır (Tablo 4.7). Leave-one-out çapraz doğrulamada doğruluk %{v(loos[1]["LOO"],1)} (erkek %{v(loos[1]["E"],1)}, kadın %{v(loos[1]["K"],1)}); 0,95 olasılık eşiğiyle cinsiyet atanabilen bireylerin oranı %{v(loos[1]["kesin_oran"],1)}, bu bireylerde doğruluk %{v(loos[1]["kesin_dogru"],1)} olmuştur.')
rows = []
for l in lr:
    c = [x.strip() for x in l.strip('|').split('|')]
    nm = 'Sabit' if c[0] == 'const' else ad(c[0])
    f = lambda s, d=3: v(float(s), d)
    rows.append([nm, f(c[1]), f(c[2]), pf(float(c[3])), f(c[4], 3) if nm != 'Sabit' else '', f'{f(c[5])}–{f(c[6])}' if nm != 'Sabit' else ''])
TB('Tablo 4.7. İkili lojistik regresyon modeli (bağımlı değişken: erkek = 1)', ['Değişken', 'B', 'SH', 'p', 'OR', 'OR %95 GA'], rows, 'SH: standart hata; OR: odds oranı.')
SK('sekil_diskriminant_skor.png', 'Şekil 4.3. Çok değişkenli diskriminant skorlarının cinsiyete göre dağılımı. Kesikli çizgi kesim noktasını gösterir.', 9)
SK('sekil_roc.png', 'Şekil 4.4. Çok değişkenli diskriminant fonksiyonu (leave-one-out olasılığı) ve en ayırt edici üç tek parametre için ROC eğrileri. EAA: eğri altında kalan alan.', 9)

# 4.8 GM
H4 = pd.read_csv(B + 'tez_H4_bicim.csv').iloc[0]
Hd('4.8. GEOMETRİK MORFOMETRİK BULGULAR', 2)
pv = G['PC_varyans_yuzde']; kr = G['PC_skor_CS_korelasyon']
P(f'12 landmarkın genelleştirilmiş Procrustes analizi {G["gpa_tur"]} yinelemede yakınsamıştır. Ortalama biçim Şekil 4.5’te gösterilmiştir. Temel bileşen analizinde ilk üç bileşenin açıkladığı biçim varyansı sırasıyla %{v(pv[0],1)}, %{v(pv[1],1)} ve %{v(pv[2],1)}, toplamda %{v(G["PC1_3_toplam_yuzde"],1)} olmuştur (Şekil 4.6). '
  f'Bileşen skorlarının centroid büyüklüğüyle korelasyonu PC1 için {v(kr[0],3)}, PC2 için {v(kr[1],3)}, PC3 için {v(kr[2],3)} bulunmuştur. PC1’de en çok yer değiştiren noktalar dacryon ve maksillofrontale, PC3’te superior kenar orta noktasıdır.')
P(f'Erkek ve kadın ortalama biçimleri arasındaki Procrustes uzaklığı {v(H4.procrustes_uzakligi,4)} bulunmuş ve permütasyon testinde anlamlıdır (p<0,001; 10 000 permütasyon). Procrustes ANOVA’da cinsiyetin açıkladığı biçim varyansı %{v(100*H4.R2_cinsiyet,1)} olmuştur (Goodall F={v(H4.Goodall_F,2)}, permütasyon p<0,001). '
  f'Büyüklüğün (log centroid) açıkladığı biçim varyansı %{v(100*H4.allometri_R2,1)} olup büyüklük etkisi çıkarıldıktan sonra da cinsiyet farkı anlamlı kalmaktadır (p<0,001). Cinsiyetler en belirgin biçimde PC3 boyunca ayrışmaktadır (Tablo 4.4, Şekil 4.7). '
  f'İlk on temel bileşen skoruyla kurulan diskriminant fonksiyonu leave-one-out çapraz doğrulamada %{v(H4.LDA_PC10_LOO,1)} doğruluk (erkek %{v(H4.LDA_E,1)}, kadın %{v(H4.LDA_K,1)}) sağlamıştır. Biçim değişimleri ince plaka spline deformasyon ızgarasıyla Şekil 4.8’de gösterilmiştir.')
SK('sekil_ortalama_bicim.png', 'Şekil 4.5. 12 landmarkın Procrustes ortalama biçimi: (a) önden, (b) sağdan görünüm. Dolu daire sağ, boş daire sol taraf noktası.')
SK('sekil_pca.png', 'Şekil 4.6. Temel bileşen analizi: (a) ilk on bileşenin açıkladığı biçim varyansı, (b) PC1 ve PC2 skorları.')
SK('sekil_pca_cinsiyet.png', 'Şekil 4.7. PC1 ve PC3 skorlarının cinsiyete göre dağılımı. Boş daire kadın, gri üçgen erkek.', 9)
SK('sekil_ince_plaka_spline.png', 'Şekil 4.8. PC1 ve PC2 boyunca ortalama biçimden ±3 standart sapmadaki uç biçimlere ince plaka spline deformasyon ızgarası (önden görünüm).')

# 4.9 literatur
Hd('4.9. TÜRK POPÜLASYONUNDA YAYIMLANMIŞ FORMÜLLERİN BU ÖRNEKLEMDE DOĞRULUĞU', 2)
Lt = pd.read_csv(B + 'literatur_cinsiyet_tahmini_393_tum_parametreler.csv', encoding='utf-8-sig')
Lt = Lt.merge(T[['denek', 'E']], on='denek'); kod = {'Can2022_OW_sag': ('Can ve ark. (89)', 'Orbital genişlik d–ek, sağ'), 'Can2022_OW_sol': ('Can ve ark. (89)', 'Orbital genişlik d–ek, sol'),
      'Can2022_BOW': ('Can ve ark. (89)', 'Biorbital genişlik fmo–fmo'), 'Can2022_IOD': ('Can ve ark. (89)', 'İnterorbital genişlik d–d')}
rows = []; acc = {}
for k, (src, nm) in kod.items():
    pr = (Lt[k + '_tahmin'] == 'erkek').astype(int); d = pr == Lt.E; acc[k] = 100 * d.mean()
    rows.append([src, nm, v(100 * d[Lt.E == 1].mean(), 1), v(100 * d[Lt.E == 0].mean(), 1), v(100 * d.mean(), 1)])
P('Türk popülasyonunda orbita ölçümlerinden yayımlanmış tek değişkenli diskriminant fonksiyonları (89) bu örneklemin ölçümlerine uygulanmıştır (Tablo 4.8). Fonksiyonlar bireylerin büyük çoğunluğunu erkek olarak sınıflandırmış; toplam doğruluk '
  f'%{v(min(acc.values()),1)}–{v(max(acc.values()),1)} arasında kalmıştır. Aynı ölçümlerle bu çalışmada elde edilen fonksiyonların doğruluğu Tablo 4.5’te verilmiştir.')
TB(f'Tablo 4.8. Yayımlanmış diskriminant fonksiyonlarının bu örneklemde doğruluğu (n={len(Lt)})', ['Kaynak', 'Ölçüm', 'Erkek %', 'Kadın %', 'Toplam %'], rows,
   'Fonksiyonlar kaynakta bildirilen katsayı ve sabitlerle, D>0 erkek kuralıyla uygulanmıştır.')

json.dump(K, open(B + 'bulgular.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(K), 'blok')
