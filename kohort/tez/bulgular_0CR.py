# 4.12 — adli raporlamaya yönelik ek analizler (ön kayıt 0CR). bulgular_icerik.py içine "tn, sn = {}, {}" satırından önce eklenir.
A1 = pd.read_csv(B + 'tez_0CR_A1_esik.csv'); A2 = pd.read_csv(B + 'tez_0CR_A2_kalibrasyon.csv').set_index('model')
A3 = pd.read_csv(B + 'tez_0CR_A3_LR.csv').set_index('model'); A3t = pd.read_csv(B + 'tez_0CR_A3_tek_LR.csv')
A4 = pd.read_csv(B + 'tez_0CR_A4_olcum_hatasi.csv'); A5 = pd.read_csv(B + 'tez_0CR_A5_alt_model.csv').set_index('set')
A6 = pd.read_csv(B + 'tez_0CR_A6_tekrarli.csv').set_index('yontem'); A7 = pd.read_csv(B + 'tez_0CR_A7_yas.csv').set_index('grup')
A8 = pd.read_csv(B + 'tez_0CR_A8_allometri.csv').set_index('model'); A9 = pd.read_csv(B + 'tez_0CR_A9_modulerlik.csv')
A10 = pd.read_csv(B + 'tez_0CR_A10_onsel.csv'); A11 = pd.read_csv(B + 'tez_0CR_A11_karisim.csv').iloc[0]
num = A1[pd.to_numeric(A1.esik, errors='coerce').notna()].copy(); num['esik'] = num.esik.astype(float)
aral = A1[A1.esik.astype(str).str.startswith('[')]; jk = A1[A1.esik.astype(str).str.startswith('jerkovic')]
def e(m, t, c): return num[(num.model == m) & (np.isclose(num.esik, t))][c].iloc[0]
def ar_(m, i, c): return aral[aral.model == m].iloc[i][c]
def jj(m): r = jk[jk.model == m].iloc[0]; return f"{float(r.esik.split('=')[1]):.2f}".replace('.', ','), r.siniflanan, r.dogruluk

Hd('4.12. ADLİ RAPORLAMAYA YÖNELİK EK ANALİZLER')
P('Bu bölümdeki analizler, çok değişkenli modellerin adli raporlamada nasıl kullanılabileceğini göstermek amacıyla, hesaplamadan önce ayrı bir ön kayıtla tanımlanmıştır. '
  'Tüm analizlerde 393 bireyin tamamı kullanılmış, değerine bakılarak hiçbir olgu dışlanmamıştır. Diskriminant fonksiyonu altı değişkenli, lojistik regresyon yedi değişkenli modeldir (Bölüm 4.8); olasılıklar birini dışarıda bırak çapraz doğrulamasından alınmıştır.')

Hd('4.12.1. Sonsal Olasılık Eşikleri ve Belirsiz Bölge', 3)
P(f'Bir birey, erkek ya da kadın olma olasılığının büyük olanı belirli bir eşiği aştığında sınıflanmış, aşmadığında “belirlenemedi” olarak kabul edilmiştir ({{T:esik}}, {{S:adli}}A). '
  f'Eşik yükseldikçe sınıflanan birey oranı azalmış, sınıflananlardaki doğruluk artmıştır. Diskriminant fonksiyonunda sınıflanan birey oranı ve doğruluk eşik 0,75’te sırasıyla %{v(e("LDA",.75,"siniflanan"),1)} ve %{v(e("LDA",.75,"dogruluk"),1)}, '
  f'0,85’te %{v(e("LDA",.85,"siniflanan"),1)} ve %{v(e("LDA",.85,"dogruluk"),1)}, 0,95’te %{v(e("LDA",.95,"siniflanan"),1)} ve %{v(e("LDA",.95,"dogruluk"),1)} bulunmuştur. '
  f'Lojistik regresyonda aynı eşiklerde sınıflanan oran %{v(e("LR",.75,"siniflanan"),1)}, %{v(e("LR",.85,"siniflanan"),1)} ve %{v(e("LR",.95,"siniflanan"),1)}, doğruluk ise %{v(e("LR",.75,"dogruluk"),1)}, %{v(e("LR",.85,"dogruluk"),1)} ve %{v(e("LR",.95,"dogruluk"),1)} olmuştur.')
P(f'Olasılık aralıklarına göre bakıldığında, diskriminant fonksiyonunda olasılığı 0,50–0,75 arasında kalan {int(ar_("LDA",0,"n"))} bireyin (%{v(ar_("LDA",0,"siniflanan"),1)}) doğruluğu %{v(ar_("LDA",0,"dogruluk"),1)}, '
  f'0,75–0,85 arasında kalan {int(ar_("LDA",1,"n"))} bireyinki %{v(ar_("LDA",1,"dogruluk"),1)}, 0,85–0,95 arasında kalan {int(ar_("LDA",2,"n"))} bireyinki %{v(ar_("LDA",2,"dogruluk"),1)}, 0,95 ve üzerindeki {int(ar_("LDA",3,"n"))} bireyinki %{v(ar_("LDA",3,"dogruluk"),1)} bulunmuştur. '
  f'Lojistik regresyonda bu değerler sırasıyla %{v(ar_("LR",0,"dogruluk"),1)}, %{v(ar_("LR",1,"dogruluk"),1)}, %{v(ar_("LR",2,"dogruluk"),1)} ve %{v(ar_("LR",3,"dogruluk"),1)} bulunmuştur. '
  f'Sınıflananlarda %95 doğruluğa ulaşmak için gereken en küçük eşik diskriminant fonksiyonunda {jj("LDA")[0]} (sınıflanan %{v(jj("LDA")[1],1)}, doğruluk %{v(jj("LDA")[2],1)}), lojistik regresyonda ise {jj("LR")[0]} olarak hesaplanmıştır (sınıflanan %{v(jj("LR")[1],1)}, doğruluk %{v(jj("LR")[2],1)}).')
P(f'Eşiklerin hiçbirinde sınıflama tek bir cinsiyete kaymamıştır. Diskriminant fonksiyonunda 0,95 eşiğinde sınıflanan oran erkeklerde %{v(e("LDA",.95,"E_kapsam"),1)}, kadınlarda %{v(e("LDA",.95,"K_kapsam"),1)} olmuş; '
  f'sınıflananlarda doğruluk erkeklerde %{v(e("LDA",.95,"E_dogr"),1)}, kadınlarda %{v(e("LDA",.95,"K_dogr"),1)} olmuştur. '
  f'Cinsiyet bilgisi kullanılmadan diskriminant skorlarına uydurulan iki bileşenli Gauss karışım modelinin bileşenleri cinsiyetle %{v(A11.uyum,1)} uyum göstermiştir; yani verideki iki doğal küme büyük ölçüde iki cinsiyete karşılık gelmektedir.')
rows = []
for t in [.5, .55, .6, .65, .7, .75, .8, .85, .9, .95]:
    rows.append([v(t, 2)] + [x for m in ('LDA', 'LR') for x in (v(e(m, t, 'siniflanan'), 1), v(e(m, t, 'dogruluk'), 1), f'{v(e(m, t, "E_dogr"), 1)} / {v(e(m, t, "K_dogr"), 1)}')])
TB('esik', 'Sonsal olasılık eşiğine göre sınıflanan birey oranı ve doğruluk (leave-one-out, n=393)',
   ['Eşik', 'ADA sınıflanan %', 'ADA doğruluk %', 'ADA E / K %', 'LR sınıflanan %', 'LR doğruluk %', 'LR E / K %'], rows,
   'ADA: altı değişkenli diskriminant fonksiyonu; LR: yedi değişkenli lojistik regresyon; E / K: sınıflanan erkek ve kadınlarda doğruluk. Olasılığın büyük olanı eşiğin altında kalan bireyler “belirlenemedi” olarak sayılmış ve doğruluğa katılmamıştır.',
   [0.7, 1.1, 1.1, 1.3, 1.1, 1.1, 1.3])

Hd('4.12.2. Kalibrasyon ve Olabilirlik Oranı', 3)
la, lb, lbt = A2.loc['LDA'], A2.loc['LR'], A2.loc['LR7_bootstrap']
P(f'Olasılıkların kalibrasyonu {{S:adli}}B’de gösterilmiştir. Diskriminant fonksiyonunda Brier skoru {v(la.brier,3)}, kalibrasyon kesişimi {v(la.kesisim,3)} ve eğimi {v(la.egim,3)}; '
  f'lojistik regresyonda Brier skoru {v(lb.brier,3)}, kesişim {v(lb.kesisim,3)} ve eğim {v(lb.egim,3)} bulunmuştur. Kesişimin sıfıra, eğimin bire yakın olması, tahmin edilen olasılıkların gözlenen erkek oranlarıyla uyumlu olduğunu göstermektedir; eğimin birin biraz altında olması olasılıkların uçlarda hafifçe abartılı olduğuna işaret etmektedir. '
  f'Lojistik regresyonun öğrenme örnekleminde hesaplanan EAA değeri {v(lbt.uygun_AUC,3)}, Brier skoru {v(lbt.uygun_brier,3)} iken, 1000 bootstrap örneklemiyle iyimserlik düzeltmesi yapıldıktan sonra EAA {v(lbt.AUC,3)}, Brier skoru {v(lbt.brier,3)} olmuştur.')
l3 = A3.loc['LDA']; r3 = A3.loc['LR']
P(f'Eşit önsel olasılık altında her birey için olabilirlik oranı (erkek olma olasılığının kadın olma olasılığına oranı) hesaplanmıştır ({{S:adli}}C). '
  f'Diskriminant fonksiyonunda olabilirlik oranının onluk logaritmasının ortancası erkeklerde {v(l3.med_log10_E,2)}, kadınlarda {v(l3.med_log10_K,2)} bulunmuştur. '
  f'Olabilirlik oranı 10’un üzerinde olan erkeklerin oranı %{v(l3.LR_gt10_E,1)}, 0,1’in altında olan kadınların oranı %{v(l3.LR_lt01_K,1)} olarak hesaplanmıştır. '
  f'Kanıtın yanlış cinsiyeti desteklediği (yanıltıcı) birey oranı erkeklerde %{v(l3.yaniltici_E,1)}, kadınlarda %{v(l3.yaniltici_K,1)}; yanlış cinsiyeti güçlü biçimde (olabilirlik oranı 10 kattan fazla) destekleyen birey oranı erkeklerde %{v(l3.guclu_yan_E,1)}, kadınlarda %{v(l3.guclu_yan_K,1)} bulunmuştur. '
  f'Log-olabilirlik oranı maliyeti (Cllr) diskriminant fonksiyonunda {v(l3.Cllr,3)}, lojistik regresyonda {v(r3.Cllr,3)} bulunmuştur; bu ölçüt bilgi vermeyen bir sistemde 1’dir ve sıfıra yaklaştıkça kanıtın gücü artar.')
t10 = A3t.sort_values('DOR', ascending=False).head(10)
P(f'Tek değişkenli fonksiyonların Youden kesim noktalarında hesaplanan tanısal olabilirlik oranları {v(A3t.DOR.min(),2)} ile {v(A3t.DOR.max(),2)} arasında değişmiştir ({{T:tekLR}}). '
  f'En yüksek değerler hacim ölçümlerinde elde edilmiştir; örneğin sol kemik sınırlı hacimde pozitif olabilirlik oranı {v(A3t.set_index("degisken").loc["hacimK_sol","LRarti"],2)}, negatif olabilirlik oranı {v(A3t.set_index("degisken").loc["hacimK_sol","LReksi"],2)} olarak hesaplanmıştır.')
TB('tekLR', 'Tanısal olabilirlik oranı en yüksek on tek değişkenli ölçüm (Youden kesim noktası, n=393)', ['Ölçüm', 'Duyarlılık %', 'Özgüllük %', 'LR+', 'LR−', 'TOO'],
   [[ad(r.degisken), v(r.duyarlilik, 1), v(r.ozgulluk, 1), v(r.LRarti, 2), v(r.LReksi, 2), v(r.DOR, 2)] for r in t10.itertuples()],
   'Erkek pozitif sınıf olarak alınmıştır. LR+: pozitif olabilirlik oranı; LR−: negatif olabilirlik oranı; TOO: tanısal olasılık oranı (LR+ / LR−). Duyarlılık ve özgüllük Bölüm 4.7’deki kesim noktalarındandır.',
   [2.8, 1, 1, 0.8, 0.8, 0.8])
SK('adli', 'sekil_adli_raporlama.png', 'Çok değişkenli modellerin adli raporlamaya yönelik başarımı (leave-one-out, n=393). (A) Sonsal olasılık eşiğine göre sınıflananlarda doğruluk (düz çizgi) ve sınıflanan birey oranı (kesikli çizgi). (B) Kalibrasyon: olasılığa göre eşit sayılı on dilimde ortalama tahmin edilen olasılık ve gözlenen erkek oranı, dikey çizgiler Wilson %95 güven aralığı, açık mavi köşegen kusursuz kalibrasyon. (C) Diskriminant fonksiyonu için Tippett grafiği: olabilirlik oranının onluk logaritması belirli bir değere (x) eşit ya da büyük olan erkek (düz mavi) ve kadın (kesikli turuncu) oranı; dikey çizgi olabilirlik oranının 1 olduğu noktadır. Koyu mavi üçgen diskriminant fonksiyonunu, turuncu daire lojistik regresyonu gösterir.', 15.5)

Hd('4.12.3. Ölçüm Hatasının Sınıflamaya Etkisi', 3)
a0 = A4.iloc[0]
P(f'Ölçüm hatasının sınıflamaya etkisi, tüm örneklemde kurulan diskriminant fonksiyonu sabit tutularak ve altı değişkenin her birine ortalamasının %1, %2,5, %5 ve %10’u büyüklüğünde rastgele hata eklenerek 500 tekrarla incelenmiştir ({{T:hata}}). '
  f'Hatasız ölçümlerde bu fonksiyonun doğruluğu %{v(a0.dogr,1)} olup %1 hata düzeyinde %{v(A4.iloc[1].dogr,1)}, %2,5’te %{v(A4.iloc[2].dogr,1)}, %5’te %{v(A4.iloc[3].dogr,1)} ve %10’da %{v(A4.iloc[4].dogr,1)} olmuştur. '
  f'0,95 eşiğinde kesin karar verilen bireylerdeki doğruluk %2,5 hata düzeyine kadar %95’in üzerinde kalmış (%{v(A4.iloc[2].dogr95,1)}), %5’te %{v(A4.iloc[3].dogr95,1)} ve %10’da %{v(A4.iloc[4].dogr95,1)} olmuştur. '
  'Bu analiz bir gözlemci güvenilirliği çalışması değildir; belirli bir ölçüm hatası düzeyinin sınıflamayı ne ölçüde etkileyeceğini gösteren bir duyarlılık analizidir.')
TB('hata', 'Ölçüm hatası senaryolarında diskriminant fonksiyonunun başarımı (500 tekrar, n=393)', ['Eklenen hata (ortalamanın %’si)', 'Doğruluk % (2,5–97,5. yüzdelik)', '0,95 eşiğinde sınıflanan %', '0,95 eşiğinde doğruluk %'],
   [[v(r.rTEM, 1), v(r.dogr, 1) + ('' if np.isnan(r.dogr_lo) else f' ({v(r.dogr_lo,1)}–{v(r.dogr_hi,1)})'), v(r.kapsam95, 1), '–' if r.rTEM == 0 else v(r.dogr95, 1)] for r in A4.itertuples()],
   'Fonksiyon tüm örneklemde kurulmuş ve sabit tutulmuştur; bu nedenle hatasız satırdaki doğruluk leave-one-out değil öğrenme örneklemi doğruluğudur.',
   [1.6, 1.6, 1.2, 1.2])

Hd('4.12.4. Parçalı Kalıntılar İçin Alt Modeller', 3)
nm = {'sag': 'Yalnız sağ orbita (10 ölçüm)', 'sol': 'Yalnız sol orbita (10 ölçüm)', 'apertur': 'Apertür ölçümleri (4)', 'kalinlik': 'Kenar kalınlıkları (4)', 'mesafe': 'İnterorbital ve biorbital mesafeler (4)', 'hacimsiz': 'Hacim içermeyen ölçümler (13)'}
P(f'Kafatasının yalnızca bir bölümünün bulunduğu durumlar için, belirli ölçüm gruplarının tümüyle kurulan diskriminant fonksiyonları {{T:altmodel}}’de verilmiştir. '
  f'Yalnız sol orbitanın on ölçümüyle %{v(A5.loc["sol","LOO"],1)}, yalnız sağ orbitanınkiyle %{v(A5.loc["sag","LOO"],1)} doğruluk elde edilmiştir. '
  f'Hacim gerektirmeyen, kuru kemik üzerinde de alınabilecek on üç ölçümle doğruluk %{v(A5.loc["hacimsiz","LOO"],1)}, yalnız apertür ölçümleriyle %{v(A5.loc["apertur","LOO"],1)}, yalnız mesafelerle %{v(A5.loc["mesafe","LOO"],1)}, yalnız kenar kalınlıklarıyla %{v(A5.loc["kalinlik","LOO"],1)} olmuştur. '
  'Kenar kalınlıklarıyla kurulan fonksiyon hiçbir bireyde 0,95 eşiğine ulaşmamıştır.')
TB('altmodel', 'Ölçüm gruplarına göre diskriminant fonksiyonlarının başarımı (leave-one-out, n=393)', ['Ölçüm grubu', 'Doğruluk %', 'Erkek %', 'Kadın %', 'EAA', '0,95 eşiğinde sınıflanan %', '0,95 eşiğinde doğruluk %'],
   [[nm[k], v(r.LOO, 1), v(r.E, 1), v(r.K, 1), v(r.AUC, 3), v(r.kapsam95, 1), v(r.dogr95, 1)] for k, r in A5.iterrows()],
   'Her gruptaki tüm ölçümler (değişken seçimi yapılmadan) kullanılmıştır. Sağ ve sol gruplar genişlik, yükseklik, derinlik, kemik sınırlı hacim, apertür alanı ve çevresi ile dört kenar kalınlığını içerir; diğer gruplarda iki tarafın ortalaması kullanılmıştır.',
   [2.6, 0.9, 0.9, 0.9, 0.8, 1.2, 1.2])

Hd('4.12.5. Tekrarlı Eğitim–Test Doğrulaması', 3)
f6, ns = A6.loc['sabit_LDA6'], A6.loc['ic_ice_secim']
P(f'Örneklem 200 kez rastgele, cinsiyete göre tabakalanarak %70 eğitim ve %30 test kümesine ayrılmıştır. Altı değişkenli fonksiyon eğitim kümesinde yeniden kurulup test kümesine uygulandığında ortalama test doğruluğu %{v(f6.ort,1)} (2,5–97,5. yüzdelik %{v(f6.lo,1)}–{v(f6.hi,1)}) bulunmuştur. '
  f'Değişken seçimi her eğitim kümesinde aşamalı yöntemle 40 aday ölçüm arasından baştan yapıldığında ortalama test doğruluğu %{v(ns.ort,1)} (%{v(ns.lo,1)}–{v(ns.hi,1)}) olmuş; her eğitim kümesinde ortalama {v(ns.sec_ort,1)} değişken (en az {int(ns.sec_min)}, en çok {int(ns.sec_max)}) seçilmiştir. '
  'En sık seçilen değişkenler sol orbital genişlik, sol inferior ve superior kenar kalınlıkları ile hacim ölçümleridir. Bu değerlerin leave-one-out doğruluğuna (%80,9) yakın olması, modelin örnekleme özgü bir uyumdan kaynaklanmadığını göstermektedir.')

Hd('4.12.6. Yaş ve Önsel Olasılığın Etkisi', 3)
P(f'Lojistik regresyona yaş eklenmesi modeli anlamlı olarak iyileştirmiş (olabilirlik oranı testi χ²={v(A7.loc["toplam","LRtest_yas_chi2"],2)}, sd=1, p={pf(A7.loc["toplam","p_yas"])}), ancak leave-one-out doğruluğunu değiştirmemiştir (her iki modelde %{v(A7.loc["toplam","yassiz"],1)}). '
  f'Ölçümlerle yaş arasındaki etkileşim terimleri modele anlamlı katkı sağlamamıştır (χ²={v(A7.loc["toplam","LRtest_etkilesim_chi2"],2)}, sd=7, p={pf(A7.loc["toplam","p_etkilesim"])}); yani ölçümlerin cinsiyeti ayırt etme biçimi yaşla değişmemektedir. '
  f'Yaş eklenmiş modelin doğruluğu 18–24 yaş grubunda %{v(A7.loc["18-24","yasli"],1)}, 25–44’te %{v(A7.loc["25-44","yasli"],1)}, 45–65’te %{v(A7.loc["45-65","yasli"],1)}; yaşsız modelinki sırasıyla %{v(A7.loc["18-24","yassiz"],1)}, %{v(A7.loc["25-44","yassiz"],1)} ve %{v(A7.loc["45-65","yassiz"],1)} bulunmuştur.')
g = lambda m, p, c: A10[(A10.model == m) & np.isclose(A10.onsel_E, p)][c].iloc[0]
P(f'Önsel olasılığın etkisi, erkek olma önsel olasılığı 0,30, 0,50 ve 0,70 alınarak incelenmiştir. Diskriminant fonksiyonunda önsel 0,30’da toplam doğruluk %{v(g("LDA",.3,"dogr"),1)} (erkek %{v(g("LDA",.3,"E"),1)}, kadın %{v(g("LDA",.3,"K"),1)}), '
  f'0,70’te %{v(g("LDA",.7,"dogr"),1)} (erkek %{v(g("LDA",.7,"E"),1)}, kadın %{v(g("LDA",.7,"K"),1)}) olmuştur. Önsel olasılık değiştikçe sınıflama önselin yönüne kaymakta, eşit önselde iki cinsiyetin doğruluğu dengelenmektedir.')

Hd('4.12.7. Allometri Düzeltmeli Biçim ve Modülerlik', 3)
P(f'Yalnız büyüklükle (log centroid büyüklüğü) kurulan diskriminant fonksiyonu %{v(A8.loc["boyut_logCS","LOO"],1)}, ilk on biçim bileşeniyle kurulan %{v(A8.loc["bicim_PC10","LOO"],1)} doğruluk vermiştir. '
  f'Biçimden cinsiyet içi havuzlanmış regresyonla büyüklüğe bağlı bileşen çıkarıldıktan sonra doğruluk %{v(A8.loc["allometri_duzeltilmis_bicim_PC10","LOO"],1)} olmuş; biçim ve büyüklük birlikte (form) kullanıldığında doğruluk yükselerek %{v(A8.loc["form_PC10+logCS","LOO"],1)} (EAA {v(A8.loc["form_PC10+logCS","AUC"],3)}) olmuştur. '
  f'Allometrik eğim iki cinsiyette farklı değildir (cinsiyet × log centroid büyüklüğü etkileşimi R²={v(A8.iloc[0].etkilesim_R2,4)}, p={pf(A8.iloc[0].etkilesim_p)}; 999 kalıntı permütasyonu).')
ha = A9[A9.hipotez.str.startswith('Ha')].set_index('grup'); hb = A9[A9.hipotez.str.startswith('Hb')].set_index('grup')
P(f'Kovaryans oranıyla yapılan modülerlik analizinde, medial noktalar (dacryon ve maxillofrontale) ile lateral ve dikey noktalar (frontomalare orbitale, ektokonşiyon, superior kenar orta noktası ve orbitale) arasında anlamlı modülerlik bulunmuştur '
  f'(CR={v(ha.loc["tum","CR"],3)}, p={pf(ha.loc["tum","p"])}; erkeklerde CR={v(ha.loc["erkek","CR"],3)}, p={pf(ha.loc["erkek","p"])}; kadınlarda CR={v(ha.loc["kadin","CR"],3)}, p={pf(ha.loc["kadin","p"])}). '
  f'Üst ve alt noktalar arasında modülerlik bulunmamıştır (CR={v(hb.loc["tum","CR"],3)}, p={pf(hb.loc["tum","p"])}). '
  'Bu bulgu, orbita girişinin medial bölümünün lateral ve dikey bölümünden görece bağımsız değiştiğini göstermektedir.')

