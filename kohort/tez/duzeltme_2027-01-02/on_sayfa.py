import re, html, sys
sys.path.insert(0,'/home/claude/duz')
F='/home/claude/duz/h/word/document.xml'; x=open(F,encoding='utf-8').read()
TX=re.compile(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)')
def ptext(p): return html.unescape(''.join(m.group(2) for m in TX.finditer(p)))
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
T=[ptext(m.group(0)) for m in P]
# --- Abstract kisaltma (300 kelime siniri) ---
def setpara(i,new):
    p=P[i].group(0); ts=list(TX.finditer(p)); assert len(ts)==1, i
    m=ts[0]; return p[:m.start()]+m.group(1)+html.escape(new,quote=False)+m.group(3)+p[m.end():]
AB19='Materials and Methods: Head-neck and paranasal sinus CT scans of 393 individuals aged 18–65 years (196 males, 197 females) from Ankara Bilkent City Hospital were evaluated retrospectively. Twelve orbital landmarks were placed and the orbital cavity was segmented in 3D Slicer; linear measurements, orbital volume, aperture area and perimeter, rim thickness and asymmetry indices were calculated. Sex differences were tested with the t test or Mann–Whitney U test with Benjamini–Hochberg correction. Sex was estimated with stepwise discriminant analysis and binary logistic regression, assessed by leave-one-out cross-validation. Shape was analysed with generalised Procrustes analysis and permutation tests.'
AB21='Conclusion: Orbital measurements estimate sex in Turkish adults with about 81% accuracy. The function can complement other methods when other cranial regions are missing or the remains are fragmentary, and the probability of being male should be reported. Cut-off points from other populations performed poorly in this sample; population-specific functions should be used.'
assert T[19].startswith('Materials and Methods') and T[21].startswith('Conclusion')
rep={19:setpara(19,AB19),21:setpara(21,AB21)}
# --- yardimci XML ---
FONT='<w:rFonts w:ascii="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman" w:hAnsi="Times New Roman"/>'
def run(t,sz=24,b=False,i=False):
    return ('<w:r><w:rPr>'+FONT+('<w:b/><w:bCs/>' if b else '')+('<w:i/><w:iCs/>' if i else '')+
            f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr><w:t xml:space="preserve">'+html.escape(t,quote=False)+'</w:t></w:r>')
def par(runs,jc='center',after=0,before=0,ind='',extra='',line=360):
    return (f'<w:p><w:pPr>{extra}<w:spacing w:before="{before}" w:after="{after}" w:line="{line}"/>{ind}<w:jc w:val="{jc}"/></w:pPr>'+''.join(runs)+'</w:p>')
def bos(n=1): return ''.join(par([run(' ')]) for _ in range(n))
PB='<w:p><w:r><w:br w:type="page"/></w:r></w:p>'
H1='<w:pStyle w:val="Heading1"/>'
def baslik(t,toc=True,pb=False): return par([run(t,28,True)],extra=(H1 if toc else '')+('<w:pageBreakBefore/>' if pb else ''),before=0,after=360)
BASLIK=T[9]
UNVAN=['T.C. SAĞLIK BİLİMLERİ ÜNİVERSİTESİ, ANKARA BİLKENT ŞEHİR HASTANESİ','SAĞLIK UYGULAMA VE ARAŞTIRMA MERKEZİ']
def kapak(ic):
    s=bos(5)
    s+=par([run(UNVAN[0],28,True)])+par([run(UNVAN[1],28,True)])
    s+=par([run('ADLİ TIP KLİNİĞİ',28,True)],before=180)
    s+=bos(5)
    s+=par([run(BASLIK.upper().replace('İ','İ'),32,True)],ind='<w:ind w:left="0" w:right="284"/>')
    s+=bos(3)+par([run('Dr. Nurcan Denli Bayır',28,True)])
    if ic: s+=bos(3)+par([run('Tez Danışmanı: ⟪unvanı, adı soyadı⟫',28,True)])
    s+=par([run('(TIPTA UZMANLIK TEZİ)',24,True)],before=360)
    s+=('<w:p><w:pPr><w:framePr w:w="8220" w:hAnchor="margin" w:vAnchor="page" w:y="14740" w:xAlign="center"/><w:jc w:val="center"/></w:pPr>'+run('ANKARA/2027',20,True)+'</w:p>')
    return s
SEC1=('<w:p><w:pPr><w:sectPr><w:type w:val="nextPage"/><w:pgSz w:w="11906" w:h="16838" w:orient="portrait"/>'
      '<w:pgMar w:top="1701" w:right="1418" w:bottom="1701" w:left="2268" w:header="708" w:footer="708" w:gutter="0"/><w:docGrid w:linePitch="360"/></w:sectPr></w:pPr></w:p>')
SEC2=('<w:p><w:pPr><w:sectPr><w:footerReference w:type="default" r:id="rId7"/><w:type w:val="nextPage"/><w:pgSz w:w="11906" w:h="16838" w:orient="portrait"/>'
      '<w:pgMar w:top="1701" w:right="1418" w:bottom="1701" w:left="2268" w:header="708" w:footer="708" w:gutter="0"/><w:pgNumType w:fmt="lowerRoman" w:start="1"/><w:docGrid w:linePitch="360"/></w:sectPr></w:pPr></w:p>')
BEYAN=('Bu tez çalışmasının kendi ürünüm olduğunu, planlanmasından yazımına kadar tüm aşamalarda bilimsel etik ilke ve kurallara uygun davrandığımı, '
       'yararlandığım tüm kaynakları kaynakçada doğru bir şekilde gösterdiğimi ve bu tezin herhangi bir bölümünün bu üniversitede veya başka bir üniversitede '
       'başka bir tez çalışması olarak sunulmadığını beyan ederim.')
etik=(baslik('ETİK BEYAN VE İNTİHAL BİLDİRİMİ',toc=False)+
      par([run('Tezin başlığı: ',24,True),run(BASLIK)],jc='both',after=120)+
      par([run('Öğrencinin adı soyadı: ',24,True),run('Dr. Nurcan Denli Bayır')],jc='both',after=120)+
      par([run('Tarih: ',24,True),run('…/…/2027')],jc='both',after=360)+
      par([run(BEYAN)],jc='both',after=720,ind='<w:ind w:firstLine="709"/>')+
      par([run('Dr. Nurcan Denli Bayır')],jc='right')+par([run('İmza')],jc='right'))
# --- Icindekiler / listeler (onbellek sonucu sonra doldurulacak) ---
TAB='<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8220"/></w:tabs>'
def satir(metin,sayfa,sol=0,ilk=''):
    return (f'<w:p><w:pPr>{TAB}<w:spacing w:before="0" w:after="60" w:line="276"/><w:ind w:left="{sol}" w:right="567" w:hanging="0"/><w:jc w:val="left"/></w:pPr>'
            + ilk + run(metin) + '<w:r><w:rPr>'+FONT+'<w:sz w:val="24"/></w:rPr><w:tab/></w:r>' + run(sayfa) + '</w:p>')
kh=T.index('KAYNAKLAR'); oz=T.index('ÖZGEÇMİŞ')
def stil(i):
    m=re.search(r'<w:pStyle w:val="(Heading[123])"',P[i].group(0)); return m.group(1) if m else None
toc=[]   # (duzey, metin)
toc.append((1,'TEŞEKKÜR')); toc+= [(1,'KISALTMALAR'),(1,'TABLO LİSTESİ'),(1,'ŞEKİL LİSTESİ')]
for i in range(8,len(P)):
    s=stil(i)
    if s and T[i].strip(): toc.append((int(s[-1]),T[i].strip()))
kap=[]
def kisa(t):
    t=re.sub(r'\s*\(\d[\d,–\- ]*\)','',t)   # atif numaralari listeye girmez
    m=re.match(r'^((?:Tablo|Şekil) \d+\.\d+\.)\s+(.*)$',t); lab,rest=m.group(1),m.group(2)
    s=re.split(r'(?<=[a-zçğıöşü0-9)])\.\s+(?=[A-ZÇĞİÖŞÜ(])',rest,maxsplit=1)[0].rstrip('.')
    s=re.sub(r'\s*\([^()]*:[^()]*\)\s*$','',s)  # sondaki kisaltma aciklamasi
    s=re.sub(r'\s*\((?:Bu çalışmanın BT verisinden üretilmiştir|[^()]*(?:uyarlanmıştır|alınmıştır))[^()]*\)','',s)
    return lab+' '+s
for i in range(24,kh):
    if re.match(r'^(Tablo|Şekil) \d+\.\d+\. ',T[i]): kap.append(('T' if T[i].startswith('Tablo') else 'S',kisa(T[i])))
import json; json.dump({'toc':toc,'kap':kap},open('/home/claude/duz/liste.json','w'),ensure_ascii=False)
YER='000'
FB='<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
FE='<w:r><w:fldChar w:fldCharType="end"/></w:r>'
ic=[satir(t,YER,sol=(0 if d==1 else 284*(d-1))) for d,t in toc]
ic[0]=ic[0].replace('</w:pPr>','</w:pPr>'+FB,1); ic[-1]=ic[-1][:-6]+FE+'</w:p>'
icind=par([run('İÇİNDEKİLER',28,True)],after=360,extra='<w:pageBreakBefore/>')+''.join(ic)
KIS=[('AM','Ölüm öncesi (antemortem)'),('BH','Benjamini–Hochberg'),('BT','Bilgisayarlı tomografi'),('ÇKBT','Çok kesitli bilgisayarlı tomografi'),
     ('d','Dacryon'),('DFA','Diskriminant fonksiyon analizi'),('DNA','Deoksiribonükleik asit'),('DSP','Diagnose Sexuelle Probabiliste'),
     ('DVI','Disaster Victim Identification (afet kurbanlarının kimliklendirilmesi)'),('EAA','Eğri altında kalan alan'),('ek','Ektokonşiyon'),
     ('fmo','Frontomalare orbitale'),('GA','Güven aralığı'),('HU','Hounsfield birimi'),('ICC','Intraclass correlation coefficient (sınıf içi korelasyon katsayısı)'),
     ('INTERPOL','Uluslararası Kriminal Polis Teşkilatı'),('KNN','k-en yakın komşu'),('LDA','Lineer diskriminant analizi'),('LR','Lojistik regresyon'),
     ('mf','Maxillofrontale'),('MRG','Manyetik rezonans görüntüleme'),('mso','Mid-supraorbitale (superior orbita kenarının orta noktası)'),('o','Orbitale'),
     ('PM','Ölüm sonrası (postmortem)'),('ROC','Receiver operating characteristic (alıcı işletim karakteristiği)'),('SHAP','Shapley additive explanations (Shapley katkı değerleri)'),
     ('SS','Standart sapma'),('TAMP','Türkiye Afet Müdahale Planı'),('TEM','Technical error of measurement (teknik ölçüm hatası)')]
import locale
sira='AaBbCcÇçDdEeFfGgĞğHhIıİiJjKkLlMmNnOoÖöPpRrSsŞşTtUuÜüVvYyZz'
key=lambda s:[sira.index(c) if c in sira else 99 for c in s[0].upper().replace('I','I')]
KIS.sort(key=lambda a:[sira.upper().index(c.upper()) if c.upper() in sira.upper() else 99 for c in a[0]])
TAB2='<w:tabs><w:tab w:val="left" w:pos="1701"/></w:tabs>'
kis=baslik('KISALTMALAR',pb=True)+''.join(f'<w:p><w:pPr>{TAB2}<w:spacing w:before="0" w:after="60" w:line="360"/><w:ind w:left="1701" w:hanging="1701"/><w:jc w:val="left"/></w:pPr>'+run(a,24,True)+'<w:r><w:tab/></w:r>'+run(b)+'</w:p>' for a,b in KIS)
tl=baslik('TABLO LİSTESİ',pb=True)+''.join(satir(t,YER) for k,t in kap if k=='T')
sl=baslik('ŞEKİL LİSTESİ',pb=True)+''.join(satir(t,YER) for k,t in kap if k=='S')
# --- birlestir ---
assert T[0]=='TEŞEKKÜR' and T[8]=='ÖZET' and P[7].group(0)==PB and P[23].group(0)==PB and T[24].startswith('1. GİRİŞ')
ON=kapak(False)+PB+bos(1)+PB+kapak(True)+SEC1+etik+PB
ARA=icind+kis+tl+sl
out=[x[:P[0].start()], ON]
for i,m in enumerate(P):
    if i>0: out.append(x[P[i-1].end():m.start()])
    p=rep.get(i,m.group(0))
    if i==23: p=SEC2
    if i==8: p=p.replace('<w:pStyle w:val="Heading1"/>','<w:pStyle w:val="Heading1"/><w:pageBreakBefore/>',1)
    out.append(p)
    if i==7: p=''
    if i==7: out[-1]=''; out.append(ARA)
out.append(x[P[-1].end():]); y=''.join(out)
y=y.replace('<w:pgNumType/><w:docGrid w:linePitch="360"/></w:sectPr></w:body>','<w:pgNumType w:fmt="decimal" w:start="1"/><w:docGrid w:linePitch="360"/></w:sectPr></w:body>')
assert 'w:fmt="decimal"' in y
open(F,'w',encoding='utf-8').write(y)
print('toc',len(toc),'tablo',sum(k=='T' for k,_ in kap),'sekil',sum(k=='S' for k,_ in kap))
print([t for k,t in kap][:6])
