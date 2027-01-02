import re,html
F='h/word/document.xml'; x=open(F,encoding='utf-8').read()
TX=re.compile(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)')
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
def setsegs(p,segs):
    ts=list(TX.finditer(p)); out=[]; last=0
    for m,s in zip(ts,segs):
        op=m.group(1)
        if 'xml:space' not in op: op=op.replace('<w:t','<w:t xml:space="preserve"',1)
        out.append(p[last:m.start()]); out.append(op+html.escape(s,quote=False)+m.group(3)); last=m.end()
    out.append(p[last:]); return ''.join(out)
def edit(p,old,new):
    ts=list(TX.finditer(p)); segs=[html.unescape(m.group(2)) for m in ts]; t=''.join(segs)
    c=t.count(old)
    if c!=1: raise SystemExit(f'BULUNAMADI/COKLU ({c}): {old[:80]}')
    a=t.index(old); b=a+len(old)
    bd=[];pos=0
    for s in segs: bd.append((pos,pos+len(s))); pos+=len(s)
    ia=next(i for i,(s,e) in enumerate(bd) if s<=a<e); ib=next(i for i,(s,e) in enumerate(bd) if s<b<=e)
    if ia==ib: s0=bd[ia][0]; segs[ia]=segs[ia][:a-s0]+new+segs[ia][b-s0:]
    else:
        sa=bd[ia][0]; sb=bd[ib][0]; segs[ia]=segs[ia][:a-sa]+new
        for i in range(ia+1,ib): segs[i]=''
        segs[ib]=segs[ib][b-sb:]
    return setsegs(p,segs)
E=[
(1193,'en küçük etki büyüklüğüne sahip interorbital genişlik için grup başına 41, orbital genişlik için 14 ve biorbital genişlik için 10 bireylik',
      'en küçük etki büyüklüğüne sahip interorbital genişlik için grup başına 42, orbital genişlik için 15 ve biorbital genişlik için 11 bireylik'),
(1244,'aynı yazılım ve aynı görüntüleme ayarlarıyla işaretlenmiştir.','aynı yazılım ve aynı görüntüleme ayarlarıyla işaretlenmiş ya da denetlenip düzeltilmiştir.'),
(1283,'Bu iki nokta, esas alınan kraniyometrik','Superior kenar orta noktası ve orbita apeksi, esas alınan kraniyometrik'),
(1286,'Elle oluşturulan segmentasyon maskesinin apertürün','Segmentasyon maskesinin apertürün'),
(1285,'Elle ve yarı otomatik segmentasyonun her ikisinin de klinik uygulamada güvenilir sayılabileceği, buna karşılık tam otomatik yöntemlerin düşük segmentasyon kalitesi nedeniyle güvenilirlik analizine alınamadığı gösterilmiştir (123). Aynı çalışmada yöntemler arasındaki mutlak hacim değerlerinin birbirinden anlamlı biçimde farklı olduğu bildirildiğinden (123),',
      'Orbita travması olgularında elle, yarı otomatik ve otomatik segmentasyonun karşılaştırıldığı bir çalışmada üç yöntemin iki orbita arasındaki hacim farkını ve duvar defekti alanını aynı doğrulukla verdiği gösterilmiştir (123). Aynı çalışmada ön kapanış sınırının belirlenmesindeki farklılık nedeniyle yöntemlerin mutlak hacim değerlerinde uyuşmadığı bildirildiğinden (123),'),
(1152,'Aynı çalışmada otomatik yöntem, düşük segmentasyon kalitesi nedeniyle güvenilirlik analizine alınamamış ve mevcut yazılımın klinik uygulamaya hazır olmadığı bildirilmiştir; yöntemler arasındaki mutlak hacim değerleri ise birbirinden anlamlı biçimde farklıdır (123).',
      'Aynı çalışmada üç yöntemin iki orbita arasındaki hacim farkını ve duvar defekti alanını aynı doğrulukla verdiği, buna karşılık ön kapanış sınırının belirlenmesindeki farklılık nedeniyle mutlak hacim değerlerinde uyuşmadığı bildirilmiştir (123).'),
(1409,'üç segmentasyon yönteminin karşılaştırıldığı bir güvenilirlik çalışmasında elle ve yarı otomatik yöntemler güvenilir bulunurken tam otomatik yöntem düşük segmentasyon kalitesi nedeniyle güvenilirlik analizine dahi alınamamıştır (123).',
      'üç segmentasyon yönteminin karşılaştırıldığı bir çalışmada yöntemlerin mutlak hacim değerlerinin, ön kapanış sınırının belirlenmesindeki farklılık nedeniyle uyuşmadığı bildirilmiştir (123).'),
(5057,'123. Chepurnyi Y, Chernohorskyi A, Kashtanova I, Kopchak A. Reliability of orbital volume measurements based on CT segmentation: comparison of manual, semiautomatic, and automatic methods.',
      '123. Chepurnyi Y, Chernohorskyi D, Prykhodko D, Poutala A, Kopchak A. Reliability of orbital volume measurements based on computed tomography segmentation: validation of different algorithms in orbital trauma patients.'),
]
yeni={}
for i,a,b in E: yeni[i]=edit(yeni.get(i,P[i].group(0)),a,b)
out=[];last=0
for i,m in enumerate(P):
    out.append(x[last:m.start()]); last=m.end(); out.append(yeni.get(i,m.group(0)))
out.append(x[last:]); open(F,'w',encoding='utf-8').write(''.join(out)); print('tamam',len(E))
