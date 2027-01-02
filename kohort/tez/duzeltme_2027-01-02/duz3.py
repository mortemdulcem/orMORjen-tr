import re
src=open('/home/claude/duz/uygula.py',encoding='utf-8').read()
ns={}; exec(src.split("yeni={}")[0].replace("exec(open('/home/claude/duz/duzeltmeler.py',encoding='utf-8').read())",""),ns)
edit=ns['edit']
F='/home/claude/duz/h/word/document.xml'; x=open(F,encoding='utf-8').read()
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
E=[
(434,'Tek araştırmacının üç düzlemde denetlediği elle ölçüm protokolü;','Tek araştırmacının üç düzlemde denetleyip düzelttiği ölçüm protokolü;'),
(459,'H₀₁: Türk erişkinlerde orbital doğrusal ölçümler, hacim ve kenar kalınlığı bakımından','H₀₁: Türk erişkinlerde orbital doğrusal ölçümler, hacim, apertür alanı ve çevresi ve kenar kalınlığı bakımından'),
(4911,'H₁ hipotezi (doğrusal ölçümler, hacim ve kenar kalınlığının','H₁ hipotezi (doğrusal ölçümler, hacim, apertür alanı ve çevresi ve kenar kalınlığının'),
(1145,'karşılaştırılması ( paranazal','karşılaştırılması (paranazal'),
(1145,'aracılığıyla ) geçici','aracılığıyla) geçici'),
(4442,'lojistik regresyonun eğri altında kalan alanı 0,899’dan 0,891’e inmiştir','lojistik regresyonun yeniden yerine koymayla hesaplanan eğri altında kalan alanı 0,899’dan 0,891’e inmiştir'),
]
yeni={}
for i,a,b in E: yeni[i]=edit(yeni.get(i,P[i].group(0)),a,b)
out=[];last=0
for i,m in enumerate(P):
    out.append(x[last:m.start()]); last=m.end(); out.append(yeni.get(i,m.group(0)))
out.append(x[last:]); open(F,'w',encoding='utf-8').write(''.join(out)); print('tamam',len(E))
