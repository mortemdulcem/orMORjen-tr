import json, sys; sys.path.insert(0,'/home/claude/tamb'); from docyap import yap
M={int(k):v for k,v in json.load(open('/home/claude/tamb/kaynak_eski_metin.json')).items()}
S=json.load(open('/home/claude/tamb/sira.json')); atifsiz=[k for k in sorted(M) if k not in S]
IS=[
 'Etik kurul onayı: Gereç ve Yöntem 3.1’de TABED karar tarihi ve sayısı (⟪tarih⟫, ⟪karar no⟫) boş. Onay yazısı bilgisayarda bulunamadı; tarih ve sayı araştırmacıdan alınacak.',
 'Güvenilirlik ve H₃: Tez konusu onay formu 30 olguda gözlemci içi ve gözlemciler arası ICC ile Bland–Altman analizi öngörüyor. Tekrar ölçüm yapılmadığı için H₃ sınanmadı; Giriş’teki üçüncü araştırma sorusu, beşinci amaç ve H₃ kalacak mı, çıkarılacak mı kararı bekleniyor.',
 'Tam metinler: Yalnız özetinden yararlanılan kaynakların tam metinleri gelince metindeki bilgiler tam metinle karşılaştırılacak.',
 'Ön kısım: Dış kapak, iç kapak, içindekiler, kısaltmalar ve şekil–tablo listeleri henüz yok. Teşekkür, Özet ve Abstract yazıldı.']
og=[('h1','EK. AÇIK KALAN İŞLER'),
    ('p','Bu ek teslimden önce kaldırılacaktır. Tamamlanan yazım notları silinmiş, yalnızca açık kalan işler bırakılmıştır.')]
og+=[('m',s) for s in IS]
yap('/home/claude/tamb/ek_baslik.docx',og); print('ek ok',len(atifsiz))
