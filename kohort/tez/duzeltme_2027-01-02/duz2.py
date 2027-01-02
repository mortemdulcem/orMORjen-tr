import re,html,sys
src=open('/home/claude/duz/uygula.py',encoding='utf-8').read()
ns={}; exec(src.split("yeni={}")[0].replace("exec(open('/home/claude/duz/duzeltmeler.py',encoding='utf-8').read())",""),ns)
edit=ns['edit']
F='/home/claude/duz/h/word/document.xml'; x=open(F,encoding='utf-8').read()
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
E=[
(1206,'tüm landmarklar araştırmacı tarafından her olguda tek tek elle işaretlenmiş, segmentasyonlar kesit kesit elle oluşturulmuş ve ölçümler bu platformda yapılmıştır.',
      'landmarklar ve segmentasyonlar, yarı otomatik araçlarla hazırlanan ön adımın ardından araştırmacı tarafından her olguda kesit kesit denetlenip elle düzeltilmiş ve ölçümler bu platformda yapılmıştır.'),
(1227,'Elle işaretlenen noktalar ve elle oluşturulan segmentasyonlar üzerinden','Araştırmacının işaretlediği ya da düzelttiği noktalar ve segmentasyonlar üzerinden'),
(1388,'Orbita hacmi, elle segmente edilen kavitenin voksel sayısından hesaplanmıştır.','Orbita hacmi, araştırmacının son biçimini verdiği kavite segmentasyonunun voksel sayısından hesaplanmıştır.'),
(1408,'Tüm landmark işaretlemeleri ve segmentasyonlar tek bir araştırmacı tarafından elle yapılmıştır.','Analize giren tüm landmarklar ve segmentasyonlar tek bir araştırmacı tarafından kesit kesit denetlenip düzeltilmiştir.'),
(1408,'Orbita kavitesi de aynı biçimde kesit kesit elle segmente edilmiştir.','Orbita kavitesinin sınırları da aynı biçimde kesit kesit denetlenmiş ve elle düzeltilmiştir.'),
(1408,'Elle işaretlenen landmark koordinatları ve elle oluşturulan segmentasyonlar üzerinden','Araştırmacının onayladığı landmark koordinatları ve segmentasyonlar üzerinden'),
(1409,'Ölçümlerin otomatik bir yazılımla değil elle yapılması bilinçli bir tercihtir.','Ölçümlerin son biçiminin otomatik bir yazılıma bırakılmayıp araştırmacı tarafından belirlenmesi bilinçli bir tercihtir.'),
(1444,'Python, elle işaretlenen noktalar ve elle oluşturulan segmentasyonlardan','Python, araştırmacının onayladığı noktalar ve segmentasyonlardan'),
(441,'böylece elle işaretlenen aynı veriden','böylece araştırmacının onayladığı aynı veriden'),
(441,'araştırmacının elle belirlediği girdilerden','araştırmacının belirlediği girdilerden'),
(4395,'aynı işaretleme sırasıyla elle işaretlenmiştir.','aynı işaretleme sırasıyla işaretlenmiş ya da denetlenip düzeltilmiştir.'),
(4906,'tüm ölçümler tek bir araştırmacı tarafından aynı yazılımda elle yapılmıştır.','tüm ölçümler tek bir araştırmacı tarafından aynı yazılımda yapılmış ve denetlenmiştir.'),
]
yeni={}
for i,a,b in E: yeni[i]=edit(yeni.get(i,P[i].group(0)),a,b)
out=[];last=0
for i,m in enumerate(P):
    out.append(x[last:m.start()]); last=m.end(); out.append(yeni.get(i,m.group(0)))
out.append(x[last:]); open(F,'w',encoding='utf-8').write(''.join(out)); print('tamam',len(E))
