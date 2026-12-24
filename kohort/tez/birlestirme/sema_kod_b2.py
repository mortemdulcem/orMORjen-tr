adim=[('PACS arşiv taraması','baş-boyun ve paranazal sinüs BT tetkikleri'),
 ('Dahil edilme ve hariç tutma ölçütleri','18–65 yaş · patoloji, cerrahi ve artefakt yok\ntek protokol, kesit kalınlığı 1,25 mm'),
 ('Seçilen tetkikler','200 erkek + 200 kadın = 400 tetkik'),
 ('Yinelenmiş kayıtların ayıklanması','görüntü verisi voksel düzeyinde karşılaştırıldı\n7 yinelenmiş kayıt çıkarıldı'),
 ('Analiz örneklemi','393 birey (196 erkek, 197 kadın) · 786 orbita'),
 ('Anonimleştirme ve 3D Slicer’a aktarım','DICOM üst verilerinin temizlenmesi, olgu kodlaması'),
 ('Landmarkların elle işaretlenmesi','Markups modülü · 12 landmark, mso ve apeks\nüç düzlemde denetim'),
 ('Orbita kavitesinin elle segmentasyonu','Segment Editor · apertür düzlemi ve apeks sınırı'),
 ('Parametrelerin hesaplanması','Segment Statistics ve Python betikleri · 43 parametre'),
 ('Geometrik morfometri','GPA, PCA, ince plaka spline, permütasyon testi'),
 ('İstatistiksel analiz','tanımlayıcı, sağ–sol ve cinsiyet karşılaştırması\nDFA, lojistik regresyon, ROC, leave-one-out')]
fig,ax=plt.subplots(figsize=(6.1,9.0)); N=len(adim); ax.set_xlim(0,10); ax.set_ylim(0,N*1.0+0.2); ax.axis('off')
xs=3.55; w=6.7; h=0.8; ys=[N-i-0.42 for i in range(N)]
for (a,b),y in zip(adim,ys): kutu(ax,xs,y,w,h,f'{a}\n{b}',fs=7.6)
for y1,y2 in zip(ys[:-1],ys[1:]): ok(ax,xs,y1-h/2,xs,y2+h/2)
yg=ys[9]; kutu(ax,8.45,yg,2.75,1.3,'Ölçüm hatası\nduyarlılık analizi\n%1–10 rastgele hata\n500 tekrar (3.10.6)',ls='--',fs=7.4)
ok(ax,8.45,yg-0.65,xs+w/2,ys[10],ls='--')
# Shows: Calisma akis semasi: PACS taramasindan istatistiksel analize 11 basamak; 400 tetkik, 7 yinelenmis kayit, 393 birey; yanda olcum hatasi duyarlilik analizi.
# Changed: guvenilirlik alt calismasi kutusu (yapilmadi) yerine olcum hatasi duyarlilik analizi kutusu.
# Methods:
# 1. Gerec ve Yontem 3.1-3.10'da tanimlanan basamaklar; sayilar 0CG kohort kaydindan (400 tetkik, 7 yineleme, 393 birey).
fig.savefig('Sekil_3_1_akis_semasi.png',dpi=DPI,bbox_inches='tight',pad_inches=0.05); check_figure(fig,'Sekil_3_1_akis_semasi.png',final_width_in=6.1,min_pt=7,bbox_inches='tight'); plt.close(fig)