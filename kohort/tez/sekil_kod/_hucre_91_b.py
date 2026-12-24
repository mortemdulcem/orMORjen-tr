import os, json, warnings; warnings.filterwarnings('ignore')
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError): apply_figure_style = set_frame = panel_letter = check_figure = lambda *a, **k: {}
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
DPI=800; W_IN=6.1; NV='#1F4E79'; BL='#2E75B6'; OR='#E07B39'; ORA='#F8CBAD'; ORD='#C55A11'
virg=FuncFormatter(lambda v,p:(f'{v:g}').replace('.',',').replace('-','−'))
def tr(x,d=2): return f'{x:.{d}f}'.replace('.',',').replace('-','−')
def SAVE(fig,ad,w,bb='tight'): fig.savefig(ad,dpi=DPI,bbox_inches=bb); check_figure(fig,ad,final_width_in=w,min_pt=8,bbox_inches=bb); plt.close(fig)
apply_figure_style(sizes=(10,9,8)); plt.rcParams['font.family']='Liberation Serif'; plt.rcParams['mathtext.fontset']='dejavuserif'
B='../ormorjen-tr/kohort/tez/'
A=pd.read_csv(B+'tez_yasgrubu_cinsiyet.csv'); L1=pd.read_csv(B+'tez_bicim_landmark_fark.csv'); ED=pd.read_csv(B+'tez_bicim_edma.csv')
CE=pd.read_csv(B+'tez_korelasyon_erkek.csv',index_col=0); CK=pd.read_csv(B+'tez_korelasyon_kadin.csv',index_col=0); PR=pd.read_csv(B+'tez_populasyon_karsilastirma.csv')
# 1 yas grubu
V4=[('hacimK_sol','Hacim, sol (cm³)'),('OW_sol','Genişlik, sol (mm)'),('BOW_ek','Biorbital (mm)'),('kal_sup_sol','Superior kalınlık, sol (mm)')]; G=['18–24','25–44','45–65']
fig,axs=plt.subplots(2,2,figsize=(W_IN,4.6),gridspec_kw={'hspace':0.55,'wspace':0.42})
for a,(v,ad),h in zip(axs.ravel(),V4,'abcd'):
    s=A[A.degisken==v].set_index('grup').loc[G]; x=np.arange(3)
    for c,off,mc,fc,ls,lab in (('E',-0.06,NV,BL,'-','Erkek'),('K',0.06,ORD,ORA,'--','Kadın')):
        m=s['ort'+c].values; ci=1.96*s['ss'+c].values/np.sqrt(s['n'+c].values)
        a.errorbar(x+off,m,yerr=ci,fmt='o',ls=ls,color=mc,mfc=fc,mec=mc,ms=5,lw=1.1,capsize=2.5,label=lab)
    lo,hi=a.get_ylim(); a.set_ylim(lo,hi+(hi-lo)*0.12)
    for i,q in enumerate(s.q.values): a.text(i,hi+(hi-lo)*0.02,'*' if q<0.05 else 'ö.d.',ha='center',va='bottom',fontsize=8.5)
    a.set_xticks(x); a.set_xticklabels(G); a.set_xlim(-0.4,2.4); a.set_ylabel(ad); a.set_xlabel('Yaş grubu (yıl)'); a.yaxis.set_major_formatter(virg); panel_letter(a,h,dx=-0.24)
axs[1,0].legend(loc='upper center',bbox_to_anchor=(1.2,-0.32),ncol=2,frameon=False)
# Shows: Yas grubunda cinsiyet farki: 4 parametrenin ortalamasi ve %95 GA, uc yas grubu, erkek (mavi) ve kadin (turuncu). Dort parametrede de fark uc yas grubunda q<0,05.
# Changed: mavi-turuncu palet.
# Methods: sekil_yasgrubu.png
# 1. 393 bireyin yasi DICOM basligindan alindi; gruplar 18-24, 25-44, 45-65 (on kayit 0CN).
# 2. Her hucrede ortalama ve %95 GA (1,96*SS/kok n).
# 3. Cinsiyet farki her yas grubunda t/Welch/Mann-Whitney ile sinandi, BH duzeltmesi yas grubu icinde; * q<0,05.
SAVE(fig,'sekil_yasgrubu.png',W_IN)
# 2 landmark
NOK=['d','mf','fmo','ek','mso','o']; AD=[f'{b}-{t}' for t in 'rl' for b in NOK]; s=L1.set_index('nokta').loc[AD]
fig,a=plt.subplots(figsize=(W_IN,2.4)); x=np.arange(12)
a.bar(x,s.uzaklik*1000,color=[NV if q<0.05 else ORA for q in s.q],edgecolor=[NV if q<0.05 else ORD for q in s.q],lw=0.6,width=0.7)
a.set_xticks(x); a.set_xticklabels([f'{b}\n{"sağ" if t=="r" else "sol"}' for t in 'rl' for b in NOK]); a.set_ylabel('Ortalama konum farkı\n(Procrustes birimi × 10⁻³)'); a.yaxis.set_major_formatter(virg)
for i,q in enumerate(s.q): a.text(i,s.uzaklik.iloc[i]*1000+0.15,'ö.d.' if q>=0.05 else '',ha='center',fontsize=8)
# Shows: Landmark basina cinsiyet farki: 12 noktada erkek-kadin ortalama konum uzakligi; koyu mavi q<0,05, acik turuncu anlamli degil; en buyuk d-sag ve mf-sol, orbitale anlamsiz.
# Changed: mavi-turuncu palet.
# Methods: sekil_landmark_fark.png
# 1. 12 landmarkin tam GPA koordinatlari (393 birey).
# 2. Her noktada erkek ve kadin ortalama konumlari arasindaki oklid uzakligi.
# 3. Anlamlilik 10 000 permutasyonla, 12 p'ye BH.
SAVE(fig,'sekil_landmark_fark.png',W_IN)
# 3 EDMA
n=12; Mx=np.full((n,n),np.nan); Q=np.full((n,n),np.nan); idx={a_:i for i,a_ in enumerate(AD)}
for r in ED.itertuples():
    i,j=sorted((idx[r.a],idx[r.b])); Mx[j,i]=r.d; Mx[i,j]=r.oran_d; Q[j,i]=r.q; Q[i,j]=r.oran_q
fig,a=plt.subplots(figsize=(W_IN,5.6)); im=a.imshow(Mx,cmap='RdBu_r' if False else matplotlib.colors.LinearSegmentedColormap.from_list('ob',[ORD,ORA,'#FFFFFF','#9DC3E6',NV]),vmin=-1.6,vmax=1.6)
for i in range(n):
    for j in range(n):
        if i!=j: v=Mx[i,j]; a.text(j,i,tr(v,1)+('' if Q[i,j]<0.05 else '°'),ha='center',va='center',fontsize=8,color='white' if abs(v)>1.0 else 'black')
lab=[f'{b} {"sağ" if t=="r" else "sol"}' for t in 'rl' for b in NOK]
a.set_xticks(range(n)); a.set_yticks(range(n)); a.set_xticklabels(lab,rotation=90); a.set_yticklabels(lab); set_frame(a,'boxed')
cb=fig.colorbar(im,ax=a,fraction=0.04,pad=0.02); cb.set_label('Cohen d (mavi: erkekte büyük, turuncu: kadında büyük)'); cb.ax.yaxis.set_major_formatter(virg)
# Shows: EDMA: 66 landmark mesafesinde cinsiyet etkisi (Cohen d), alt ucgen ham mm, ust ucgen centroid buyuklugune oranli; mavi erkekte, turuncu kadinda buyuk; ham 59/66, oranli 32/66 q<0,05.
# Changed: isaretli mavi-turuncu iraksak renk skalasi.
# Methods: sekil_edma_matris.png
# 1. 393 bireyde 12 landmark arasindaki 66 oklid mesafesi (mm).
# 2. Alt ucgen: ham mesafede erkek-kadin Cohen d; ust ucgen: mesafe/centroid buyuklugu oraninda Cohen d.
# 3. Sinama t/Welch/Mann-Whitney, 66 p'ye BH; ° isaretli hucreler anlamli degil.
SAVE(fig,'sekil_edma_matris.png',W_IN)
# 4 korelasyon
kis={'OW_ort':'OW','OH_ort':'OH','derinlik_ort':'Der','hacimK_ort':'Hac','OI_ort':'OI','APalan_ort':'APa','APcevre_ort':'APç','kal_sup_ort':'Ksup','kal_inf_ort':'Kinf','kal_med_ort':'Kmed','kal_lat_ort':'Klat','IOD_mf':'IODmf','IOD_d':'IODd','BOW_ek':'BOWek','BOW_fmo':'BOWfmo','centroid':'CS'}
v=list(CE.columns); k=len(v); R=np.where(np.tril(np.ones((k,k)),-1)==1,CE.values,CK.values); np.fill_diagonal(R,np.nan)
fig,a=plt.subplots(figsize=(W_IN,5.9)); im=a.imshow(R,cmap=matplotlib.colors.LinearSegmentedColormap.from_list('ob',[ORD,ORA,'#FFFFFF','#9DC3E6',NV]),vmin=-1,vmax=1)
for i in range(k):
    for j in range(k):
        if i!=j: a.text(j,i,tr(R[i,j],1),ha='center',va='center',fontsize=8,color='white' if abs(R[i,j])>0.65 else 'black')
a.set_xticks(range(k)); a.set_yticks(range(k)); a.set_xticklabels([kis[c] for c in v],rotation=90); a.set_yticklabels([kis[c] for c in v]); set_frame(a,'boxed')
cb=fig.colorbar(im,ax=a,fraction=0.04,pad=0.02); cb.set_label('Pearson r (mavi: pozitif, turuncu: negatif)'); cb.ax.yaxis.set_major_formatter(virg)
# Shows: Korelasyon matrisleri: 16 parametre, alt ucgen erkek (n=196), ust ucgen kadin (n=197); mavi pozitif, turuncu negatif r; iki cinsiyet arasi en buyuk fark 0,267.
# Changed: isaretli mavi-turuncu iraksak renk skalasi.
# Methods: sekil_korelasyon_cinsiyet.png
# 1. Sag-sol ortalamasi alinan 11 parametre ile IOD, BOW ve centroid buyuklugu.
# 2. Pearson r erkek ve kadinda ayri hesaplandi; hucredeki sayi r (bir ondalik).
SAVE(fig,'sekil_korelasyon_cinsiyet.png',W_IN)
# 5 orman
kisa_olc={'Orbita genişliği (mf–ek)':'Genişlik (mf–ek)','Orbita yüksekliği':'Yükseklik','Apertür çevresi':'Apertür çevresi','İnterorbital mesafe (mf–mf)':'İnterorbital (mf–mf)','Biorbital genişlik (ek–ek)':'Biorbital (ek–ek)','Orbita hacmi':'Hacim','Apertür alanı':'Apertür alanı','Orbita genişliği (d–ek), sol':'Genişlik (d–ek), sol','Orbita genişliği (d–ek), sağ':'Genişlik (d–ek), sağ','Orbita yüksekliği, sol':'Yükseklik, sol','Orbita yüksekliği, sağ':'Yükseklik, sağ','Orbital indeks (d–ek), sol':'İndeks (d–ek), sol','Orbital indeks (d–ek), sağ':'İndeks (d–ek), sağ'}
kisa_ulke={'Türkiye (Adana)':'Türkiye','Çin':'Çin','Gana':'Gana','Güney Afrika (Siyah)':'G. Afrika, Siyah','Güney Afrika (Beyaz)':'G. Afrika, Beyaz'}
P2=PR[PR.uyum!='uyumsuz'].copy(); P2['se']=np.sqrt((P2.tr_n+P2.lit_n)/(P2.tr_n*P2.lit_n)+P2.g**2/(2*(P2.tr_n+P2.lit_n)))
P2['etiket']=P2.ulke.map(kisa_ulke)+' — '+P2.olcum.map(kisa_olc)+np.where(P2.uyum=='kısmen',' †','')
et=list(dict.fromkeys(P2.etiket)); yy={e:i for i,e in enumerate(et[::-1])}
fig,a=plt.subplots(figsize=(W_IN,0.21*len(et)+0.9)); fig.subplots_adjust(left=0.37,right=0.98,top=0.99,bottom=0.09)
for i in range(len(et)):
    if i%2==0: a.axhspan(i-0.5,i+0.5,color='#F2F7FC',zorder=0,lw=0)
for c,off,mc,fc in (('E',0.17,NV,BL),('K',-0.17,ORD,ORA)):
    s=P2[P2.cinsiyet==c]; y_=np.array([yy[e] for e in s.etiket])+off
    a.errorbar(s.g,y_,xerr=1.96*s.se,fmt='o',ms=3.8,mfc=fc,mec=mc,color=mc,lw=0.9,capsize=0,label='Erkek' if c=='E' else 'Kadın')
a.axvline(0,color='0.45',lw=0.7); a.set_yticks(range(len(et))); a.set_yticklabels(et[::-1]); a.set_xlabel('Hedges g (Türk − kaynak), %95 GA'); a.xaxis.set_major_formatter(virg)
a.legend(loc='lower right',frameon=False); a.set_ylim(-0.7,len(et)-0.3)
# Shows: Populasyon karsilastirmasi: tanimi uyumlu 25 olcum, Turk orneklemi ile kaynak arasi Hedges g ve %95 GA, erkek mavi, kadin turuncu; 52 karsilastirmanin 41'i BH q<0,05.
# Changed: mavi-turuncu palet, satir seritleri.
# Methods: sekil_populasyon_orman.png
# 1. Yayimlanmis BT/KIBT calismalarinin cinsiyete gore ortalama, SS ve n degerleri (on kayit 0CN secim kurali).
# 2. Turk degeri ayni tanimla bu calismanin 393 bireyinden (d-ek genisligi landmarklardan hesaplandi).
# 3. Welch t ve Hedges g ozet istatistiklerden; tanimi uyumsuz olcumler cizilmedi; † kismen uyumlu tanim.
SAVE(fig,'sekil_populasyon_orman.png',W_IN,bb=None)