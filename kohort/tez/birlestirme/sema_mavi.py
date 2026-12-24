import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
DPI=800; NV='#1F4E79'
plt.rcParams.update({'font.family':'Liberation Serif','savefig.dpi':DPI})
# ---- Sekil 2.1: DVI asamalari (dolgu beyaz, cerceve mavi, yazi siyah)
A=[('Aşama 1 — Felaket sahası',['Olay yerinin suç yeri gibi işleme alınması','Kalıntıların ve kişisel eşyaların aranması, toplanması','Her kalıntıya benzersiz referans numarası verilmesi','Konumun GPS ile haritalanması, fotoğraflanması','Delil zinciri ve çapraz bulaşmanın önlenmesi']),
('Aşama 2 — Ölüm sonrası (PM) veri toplama',['Otopsi; ölüm nedeni ve zamanı','Adli antropolojik biyolojik profil (cinsiyet, yaş, boy, köken)','Parmak izi alınması; adli odontolojik inceleme','Tıbbi görüntüleme ve DNA örneklemesi','Verilerin pembe INTERPOL PM formuna işlenmesi']),
('Aşama 3 — Ölüm öncesi (AM) veri toplama',['Ailelerle görüşme; kayıp kişi bilgilerinin derlenmesi','Tıbbi kayıtlar: ameliyat, kırık, implant','Diş hekimi kayıtları ve röntgenleri; parmak izi kayıtları','Ayırt edici özellikler; aileden referans DNA örneği','Verilerin sarı INTERPOL AM formuna işlenmesi']),
('Aşama 4 — Uzlaştırma',['PM ve AM verilerinin karşılaştırılması','En az bir birincil yöntemde kesin eşleşme aranması','Dosyaların kalite güvence denetiminden geçirilmesi','Kimliklendirme Kurulu; karşılaştırma raporu ve belgesi','Ölüm belgesi ve kalıntıların aileye teslimi']),
('Aşama 5 — Faaliyetlerin gözden geçirilmesi ve hazırlık',['Günlük performans değerlendirmeleri','Tarafsız bir üye tarafından genel operasyon değerlendirmesi','Öğrenilen derslerin paylaşılması ve planların güncellenmesi'])]
fig=plt.figure(figsize=(6.1,8.3)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,6.1); ax.set_ylim(0,8.3); ax.axis('off')
y=8.22; X0,W=0.05,5.55; gap=0.2; LH=0.205; pos=[]
for k,(t,items) in enumerate(A):
    h=0.36+LH*len(items)+0.1
    ax.add_patch(FancyBboxPatch((X0,y-h),W,h,boxstyle='round,pad=0,rounding_size=0.06',fc='white',ec=NV,lw=1.1))
    ax.plot([X0,X0+W],[y-0.34,y-0.34],color=NV,lw=0.9)
    ax.text(X0+0.12,y-0.17,t,color='black',fontsize=10,fontweight='bold',va='center')
    for i,s in enumerate(items): ax.text(X0+0.2,y-0.36-0.06-LH*(i+0.5),'•  '+s,fontsize=9,va='center',color='black')
    pos.append((y,y-h))
    if k<4: ax.annotate('',xy=(X0+W/2,y-h-gap),xytext=(X0+W/2,y-h),arrowprops=dict(arrowstyle='-|>',color=NV,lw=1.1,shrinkA=0,shrinkB=0))
    y=y-h-gap
ya,yb=(pos[1][0]+pos[1][1])/2,(pos[2][0]+pos[2][1])/2; xr=X0+W
ax.plot([xr,xr+0.18,xr+0.18,xr],[ya,ya,yb,yb],color=NV,lw=1.1,ls='--')
ax.text(xr+0.27,(ya+yb)/2,'eş zamanlı',rotation=90,va='center',ha='center',fontsize=9,color='black')
fig.savefig('Sekil_2_1.png',dpi=DPI); plt.close(fig)
# ---- Sekil 3.1: akis semasi
def kutu(ax,x,y,w,h,t,ls='-',fs=7.6):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=0.08',fc='white',ec=NV,lw=1.1,ls=ls))
    ax.text(x,y,t,ha='center',va='center',fontsize=fs,color='black',linespacing=1.25)
def ok(ax,x1,y1,x2,y2,ls='-'):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color=NV,lw=1.0,ls=ls,shrinkA=0,shrinkB=0))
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
for (a,b),y in zip(adim,ys): kutu(ax,xs,y,w,h,f'{a}\n{b}')
for y1,y2 in zip(ys[:-1],ys[1:]): ok(ax,xs,y1-h/2,xs,y2+h/2)
yg=ys[9]; kutu(ax,8.45,yg,2.75,1.3,'Ölçüm hatası\nduyarlılık analizi\n%1–10 rastgele hata\n500 tekrar (3.10.6)',ls='--',fs=7.4)
ok(ax,8.45,yg-0.65,xs+w/2,ys[10],ls='--')
fig.savefig('Sekil_3_1_akis_semasi.png',dpi=DPI,bbox_inches='tight',pad_inches=0.05); plt.close(fig)
