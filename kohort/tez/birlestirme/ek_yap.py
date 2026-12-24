import json, sys; sys.path.insert(0,'/home/claude/tamb'); from docyap import yap
M={int(k):v for k,v in json.load(open('/home/claude/tamb/kaynak_eski_metin.json')).items()}
S=json.load(open('/home/claude/tamb/sira.json')); atifsiz=[k for k in sorted(M) if k not in S]
IS=[
 'Etik kurul onayı: Gereç ve Yöntem 3.1’de TABED karar tarihi ve sayısı (⟪tarih⟫, ⟪karar no⟫) boş. Onay yazısı bilgisayarda bulunamadı; tarih ve sayı araştırmacıdan alınacak.',
 'Yazılım: TABED başvuru formu (4.11) ve tez konusu onay formu SPSS 26 ve MorphoJ 1.08 bildiriyor; analizler Python ile yapıldı. Etik kurula bilgi yazısı verilip verilmeyeceğine araştırmacı ve danışman karar verecek.',
 'Güvenilirlik ve H₃: Tez konusu onay formu 30 olguda gözlemci içi ve gözlemciler arası ICC ile Bland–Altman analizi öngörüyor. Tekrar ölçüm yapılmadığı için H₃ sınanmadı; Giriş’teki üçüncü araştırma sorusu, beşinci amaç ve H₃ bu durumda kalacak mı, çıkarılacak mı kararı bekleniyor.',
 'Sayfa oranı: Genel Bilgiler ana metnin 204 sayfasının 74’ünü (%36) oluşturuyor; kılavuz üçte biri aşmamasını istiyor. Yaklaşık 6 sayfalık kısaltma (2.2 ve 2.5’ten) danışman onayıyla yapılacak.',
 'Literatür tarama stratejisi: Metinde “rastlanmamıştır” denen yerler için kullanılan veri tabanları, anahtar kelimeler ve tarih aralığı Gereç ve Yöntem’e eklenecek; bilgiler araştırmacıdan alınacak.',
 'Yalnız özetinden yararlanılan kaynaklar: Erdem 2025, Meral 2022, Otu 2025, Ekizoglu 2016, Dereli 2018, Krešić 2023, Packirisamy 2024, Graillon 2017, Husmann 2011, Walker 2008, Walker 2022, Ugradar 2019, Sarkar 2021, Deveci 2000, Colman 2019 ve Phantawong 2026. Tam metinler gelirse metindeki bilgiler tam metinle karşılaştırılacak.',
 'Ön kısım: Dış kapak, iç kapak, teşekkür, içindekiler, kısaltmalar ve şekil–tablo listeleri henüz yok. Özet ve Abstract yazıldı.',
 'Atıf almayan kaynaklar: Aşağıdaki 11 kaynak metinde hiç geçmiyor; otomatik segmentasyon dönemi taslaklarından kalmıştır. Silinmeleri önerilir; karar araştırmacınındır.']
og=[('h1','EK. AÇIK KALAN İŞLER VE ATIF ALMAYAN KAYNAKLAR'),
    ('p','Bu ek teslimden önce kaldırılacaktır. Tamamlanan yazım notları silinmiş, yalnızca açık kalan işler bırakılmıştır.')]
og+=[('m',s) for s in IS]+[('k',f'[eski no {o}] {M[o]}') for o in atifsiz]
yap('/home/claude/tamb/ek_baslik.docx',og); print('ek ok',len(atifsiz))
