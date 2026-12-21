import re, html
F='u/word/document.xml'; x=open(F,encoding='utf-8').read()
def paras(): return [(m.start(), m.end()) for m in re.finditer(r'<w:p[ >].*?</w:p>', x, flags=re.S)]
def txt(p): return html.unescape(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p)))
def find(snip):
    hits=[(a,b) for a,b in paras() if snip in txt(x[a:b])]; assert len(hits)==1,(snip,len(hits)); return hits[0]
def esc(t): return html.escape(t, quote=False)
def set_text(snip, new):
    """paragrafin metnini new yap; ilk run bicimini koru"""
    global x; a,b=find(snip); p=x[a:b]
    ppr=re.search(r'<w:pPr>.*?</w:pPr>',p,flags=re.S); ppr=ppr.group(0) if ppr else ''
    rpr=re.search(r'<w:r>\s*(<w:rPr>.*?</w:rPr>)',p,flags=re.S) or re.search(r'<w:r [^>]*>\s*(<w:rPr>.*?</w:rPr>)',p,flags=re.S)
    rpr=rpr.group(1) if rpr else ''
    op=re.match(r'<w:p[^>]*>',p).group(0)
    x=x[:a]+f'{op}{ppr}<w:r>{rpr}<w:t xml:space="preserve">{esc(new)}</w:t></w:r></w:p>'+x[b:]
def repl(snip_old, snip_new):
    a,b=find(snip_old); t=txt(x[a:b]); assert t.count(snip_old)==1; set_text(snip_old, t.replace(snip_old, snip_new))
def insert_after(snip, new, like=None):
    """snip paragrafindan sonra, like paragrafinin biciminde yeni paragraf"""
    global x; a,b=find(snip); la,lb=find(like or snip); p=x[la:lb]
    ppr=re.search(r'<w:pPr>.*?</w:pPr>',p,flags=re.S); ppr=ppr.group(0) if ppr else ''
    rpr=re.search(r'<w:r(?: [^>]*)?>\s*(<w:rPr>.*?</w:rPr>)',p,flags=re.S); rpr=rpr.group(1) if rpr else ''
    x=x[:b]+f'<w:p>{ppr}<w:r>{rpr}<w:t xml:space="preserve">{esc(new)}</w:t></w:r></w:p>'+x[b:]
def del_row(snip):
    global x; a,b=find(snip); s=max(x.rfind('<w:tr>',0,a), x.rfind('<w:tr ',0,a)); e=x.index('</w:tr>',b)+7; x=x[:s]+x[e:]

# 9 — yinelenmis kayit
repl('her bireyin veri setinde bir kez temsil edilmesi sağlanmıştır.',
 'her bireyin veri setinde bir kez temsil edilmesi sağlanmıştır. Bu amaçla tetkik kayıtlarının yanı sıra tüm tetkiklerin görüntü verisi voksel düzeyinde birbiriyle karşılaştırılmış; aynı görüntünün yinelenmiş kaydı olduğu saptanan tetkiklerden yalnızca biri analize alınmıştır.')
# 4 — kesit kalinligi
repl('Bu nedenle çalışmaya yalnızca 1 mm ve altı kesit kalınlığındaki tetkikler alınmıştır (120).',
     'Bu nedenle tüm olgularda aynı kesit kalınlığı (1,25 mm) ve aynı rekonstrüksiyon kerneli kullanılmıştır (120).')
# 5 — 12 landmark
repl('İlk beş nokta her iki tarafta işaretlenerek geometrik morfometrik analizde kullanılan 12 landmarklık konfigürasyonu oluşturmuş; mso ve apeks yalnızca doğrusal ölçümlerde kullanılmıştır.',
     'İlk altı nokta (d, mf, fmo, ek, o ve mso) her iki tarafta işaretlenerek geometrik morfometrik analizde kullanılan 12 landmarklık konfigürasyonu oluşturmuş; orbita apeksi yalnızca doğrusal ölçümlerde kullanılmıştır.')
repl('orbita yüksekliğinin ölçülmesi için kullanılmıştır','orbita yüksekliğinin ölçülmesinde ve geometrik morfometrik konfigürasyonda kullanılmıştır')
# 8 — hacim
set_text('Segmente edilen kavitenin voksel hacmi','Segmente edilen kavitenin voksel hacmi; ön sınır yüzeyinin 1 mm’den daha önünde kalan vokseller çıkarılarak (kırpılmamış hacim ayrıca raporlanmıştır)')
repl('kavite apeks noktasının 4 mm önünde sonlandırılmıştır.',
 'kavite apeks noktasının 4 mm önünde sonlandırılmıştır. Elle oluşturulan segmentasyon maskesinin apertürün önüne taşan bölümünün hacmi büyütmemesi için, orbita kenarı konturu üzerinden kurulan ön sınır yüzeyinin 1 mm’den daha önünde kalan vokseller hacimden çıkarılmıştır; bu biçimde elde edilen değer orbital hacim olarak raporlanmış, maskenin kırpılmamış hacmi ise ayrıca verilmiştir.')
# 7 — kalinlik sag/sol
for s in ('mso bölgesinde','Orbitale bölgesinde','Maksillofrontale bölgesinde','Ektokonşiyon bölgesinde'):
    a,b=find(s+' bölgesel kalınlık medyanı'); t=txt(x[a:b]); set_text(s+' bölgesel kalınlık medyanı', t+' (sağ ve sol)')
# 15 — apertur alani/cevresi tanimi
set_text('Apertür düzlemi üzerindeki alan','Orbita kenarı konturundan Newell yöntemiyle hesaplanan alan (sağ ve sol)')
set_text('Apertür düzlemi üzerindeki çevre uzunluğu','Orbita kenarı konturunun çevre uzunluğu (sağ ve sol)')
# 6 — asimetri satiri
set_text('19–24','19–25')
set_text('Genişlik, yükseklik, derinlik, hacim, orbital indeks ve apertür alanı için |sağ − sol| / ortalama',
 'Genişlik, yükseklik, derinlik, hacim, orbital indeks, apertür alanı ve apertür çevresi için [(sağ − sol) / ((sağ + sol) / 2)] × 100 (işaretli); yönlü asimetri indeksin sıfırdan farkıyla değerlendirilir')
del_row('Asimetrinin yönünün ve türünün sınıflandırılması')
# 3 — Procrustes ANOVA
set_text("Procrustes ANOVA'da dalgalı asimetrinin",
 'Dalgalı asimetrinin ölçüm hatasından ayrılabilmesi için örneklerin tamamının yinelenen biçimde sayısallaştırılması gerekmektedir (133). Bu çalışmada yinelenen sayısallaştırma yalnızca güvenilirlik alt örnekleminde yapıldığından dalgalı asimetri ölçüm hatasından ayrı olarak nicelendirilmemiş ve asimetriye ilişkin çıkarım yönlü asimetriyle sınırlı tutulmuştur. Dalgalı asimetri çalışmalarında ölçüm hatası sıklıkla ciddi bir sorun oluşturduğundan (126), bireysel asimetri büyüklükleri yalnızca betimleyici olarak sunulmuştur.')
repl('Biçim farklılıklarının istatistiksel olarak değerlendirilmesinde Procrustes ANOVA uygulanmış, biçim temelli cinsiyet ayrımı için ise biçim koordinatları üzerinde diskriminant fonksiyon analizi yapılmıştır (80).',
 'Biçimde cinsiyet farkı, kadın ve erkek ortalama biçimleri arasındaki Procrustes uzaklığının cinsiyet etiketleri rastgele yer değiştirilerek yapılan permütasyon testiyle (10 000 permütasyon) sınanmış; cinsiyetin açıkladığı biçim varyansı Procrustes uzaklıklarına dayalı Goodall F istatistiğiyle hesaplanmış ve anlamlılığı aynı permütasyon yaklaşımıyla değerlendirilmiştir. Allometri, biçim koordinatlarının log centroid büyüklüğüne çok değişkenli regresyonuyla incelenmiş; büyüklükten bağımsız cinsiyet etkisi, büyüklük modelde tutulduğunda cinsiyetin ek olarak açıkladığı biçim varyansı olarak permütasyonla sınanmıştır. Biçim temelli cinsiyet ayrımı için ilk on temel bileşen skoru üzerinde diskriminant fonksiyon analizi yapılmış ve doğruluğu leave-one-out çapraz doğrulamasıyla hesaplanmıştır (80).')
repl('Geometrik morfometrik veride ölçüm hatası ayrıca Procrustes ANOVA ile değerlendirilmiştir;',
 'Geometrik morfometrik veride ölçüm hatası ayrıca, aynı olgunun iki sayısallaştırması arasındaki Procrustes uzaklıklarının bireyler arası Procrustes uzaklıklarıyla karşılaştırılmasıyla değerlendirilmiştir;')
set_text('Genelleştirilmiş Procrustes analizi, Procrustes ANOVA, temel bileşen analizi',
 'Genelleştirilmiş Procrustes analizi, Procrustes uzaklığı ve Goodall F ile permütasyon testi, temel bileşen analizi, temel bileşen skorları üzerinde diskriminant fonksiyon analizi')
# 9 — 3.10.1
repl('için bağımsız örneklem t testi, göstermeyenler için','için bağımsız örneklem t testi (varyanslar homojen değilse Welch düzeltmesiyle), göstermeyenler için')
repl('Sağ ve sol taraf karşılaştırmaları eşleştirilmiş örneklem testleriyle yapılmıştır.',
 'Sağ ve sol taraf karşılaştırmaları, farkların dağılımına göre eşleştirilmiş örneklem t testi ya da Wilcoxon işaretli sıralar testiyle yapılmış ve bu karşılaştırmalarda Bonferroni düzeltmesi uygulanmıştır.')
a,b=find('Yaşın parametreler üzerindeki etkisi korelasyon'); t=txt(x[a:b])
i=t.index('Yaşın parametreler üzerindeki etkisi korelasyon'); j=t.index('değerlendirilmiştir.',i)+len('değerlendirilmiştir.')
t=t[:i]+'Yaşın parametreler üzerindeki etkisi Pearson (normal dağılmayan değişkenlerde Spearman) korelasyon analiziyle, tüm örneklemde ve her cinsiyette ayrı ayrı incelenmiştir. Orbital apertürün yaşla genişlediği bildirildiğinden (58), yaşla ilişkili bulunan parametrelerde cinsiyet etkisi, yaşın ortak değişken olarak eklendiği kovaryans analiziyle yeniden değerlendirilmiş; yaş ayrıca aşamalı diskriminant fonksiyonuna eklenerek sınanmıştır.'+t[j:]
t=t.replace('yanlış keşif oranını denetleyen çoklu karşılaştırma düzeltmesi uygulanmış','yanlış keşif oranını denetleyen Benjamini–Hochberg düzeltmesi uygulanmış')
t=t.replace('p değerleri birlikte raporlanmıştır.','p değerleri birlikte raporlanmıştır. Kalite denetiminde uyarı alan bireyler analizden çıkarılmamış; cinsiyet karşılaştırmaları bu bireyler çıkarılarak yinelenmiş ve sonuçların bu bireylere duyarlılığı ayrıca raporlanmıştır.')
set_text('Yaşın parametreler üzerindeki etkisi korelasyon', t)
# 10 + 9 — 3.10.2
repl('Ardından aşamalı (stepwise) yöntemle, değişken giriş-çıkış ölçütü Wilks lambda değeri olacak biçimde çok değişkenli diskriminant fonksiyonları ve ikili lojistik regresyon modelleri oluşturulmuş;',
 'Ardından aşamalı (stepwise) yöntemle çok değişkenli diskriminant fonksiyonu (değişken seçimi Wilks lambda ölçütüyle; giriş p<0,05, çıkış p>0,10) ve ileri aşamalı ikili lojistik regresyon modeli (değişken seçimi Wald ölçütüyle; giriş p<0,05, çıkış p>0,10) oluşturulmuş;')
repl('ve eğri altında kalan alan %95 güven aralığıyla birlikte verilmiştir.','ve eğri altında kalan alanın %95 güven aralığı 2000 yinelemeli bootstrap yöntemiyle hesaplanmıştır.')
# 9 — 3.10.3 yeni alt bolum (Tablo 3.3 sonrasi, 3.11 oncesi)
a,b=find('3.11. VERİ GÜVENLİĞİ VE MAHREMİYET'); s=x.rindex('</w:tbl>',0,a)+8
body='Türk ve diğer popülasyonlarda orbita ölçümleriyle cinsiyet tahmini için yayımlanmış ölçütlerin bu örneklemdeki doğruluğu ayrıca sınanmıştır. Genel Bilgiler bölümünde özetlenen çalışmalardan, bu çalışmadaki ölçümlerle aynı tanıma sahip ölçümler için bildirilen kadın ve erkek ortalamaları alınmış ve iki ortalamanın orta noktası kesim noktası olarak kullanılmıştır. Yayımlanmış diskriminant fonksiyonu bulunan çalışmada (89) kaynakta bildirilen katsayılar doğrudan uygulanmıştır. İki orbitanın toplam hacmini bildiren çalışmada (100) değer ikiye bölünerek tek orbita değerine dönüştürülmüştür. Her ölçüt için erkeklerde, kadınlarda ve toplamda doğru sınıflama oranları hesaplanmıştır.'
ha,hb=find('3.10.2. Diskriminant Fonksiyon Analizi'); hp=x[ha:hb]; ba,bb=find('Her model için yalnızca genel doğruluk'); bp=x[ba:bb]
def mk(p,t):
    ppr=re.search(r'<w:pPr>.*?</w:pPr>',p,flags=re.S); ppr=ppr.group(0) if ppr else ''
    rpr=re.search(r'<w:r(?: [^>]*)?>\s*(<w:rPr>.*?</w:rPr>)',p,flags=re.S); rpr=rpr.group(1) if rpr else ''
    return f'<w:p>{ppr}<w:r>{rpr}<w:t xml:space="preserve">{esc(t)}</w:t></w:r></w:p>'
x=x[:s]+mk(hp,'3.10.3. Yayımlanmış Ölçütlerin Bu Örneklemde Sınanması')+mk(bp,body)+x[s:]
open(F,'w',encoding='utf-8').write(x); print('yazildi')
