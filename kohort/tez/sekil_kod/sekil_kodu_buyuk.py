import os, json, csv, warnings; warnings.filterwarnings('ignore')
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError): apply_figure_style = set_frame = panel_letter = check_figure = lambda *a, **k: {}
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import roc_curve, roc_auc_score
DPI=800; W_IN=6.1
virg=FuncFormatter(lambda v,p:(f'{v:g}').replace('.',',').replace('-','−'))
def vf(a): a.xaxis.set_major_formatter(virg); a.yaxis.set_major_formatter(virg)
def SAVE(fig,ad,w): fig.savefig(ad,dpi=DPI); check_figure(fig,ad,final_width_in=w,min_pt=8); plt.close(fig)
apply_figure_style(sizes=(10,9,8)); plt.rcParams['font.family']='Liberation Serif'; plt.rcParams['mathtext.fontset']='dejavuserif'; [plt.rcParams.__setitem__(k,'#1F4E79') for k in ('boxplot.boxprops.color','boxplot.whiskerprops.color','boxplot.capprops.color','boxplot.flierprops.markeredgecolor','lines.color','patch.edgecolor')]
B='../ormorjen-tr/kohort/tez/'
# ---- ortak veri
LM=json.load(open(B+'landmark12_393.json'))
R={r['denek']:r for r in csv.DictReader(open(B+'kohort400.csv',encoding='utf-8')) if r['analize_girer']=='1'}
NOK=['d','mf','fmo','ek','mso','o']; AD=[f'{b}-{t}' for t in 'rl' for b in NOK]; DEN=sorted(R,key=lambda d:int(d[5:]))
X=np.array([[LM[d]['P'][a] for a in AD] for d in DEN]); n=len(X)
def rot(A,Bm):
    U,_,Vt=np.linalg.svd(A.T@Bm); D_=np.eye(3); D_[2,2]=np.sign(np.linalg.det(U@Vt)); return U@D_@Vt
Z=X-X.mean(1,keepdims=True); Z/=np.sqrt((Z**2).sum((1,2)))[:,None,None]; M=Z[0].copy()
for _ in range(200):
    Y=np.array([z@rot(z,M) for z in Z]); M2=Y.mean(0); M2/=np.sqrt((M2**2).sum()); M2=M2@rot(M2,M)
    if np.abs(M2-M).max()<1e-12: break
    M=M2
V=Y.reshape(n,-1); Vc=V-V.mean(0); _,s_,Wt=np.linalg.svd(Vc,full_matrices=False); var=s_**2/(n-1); pay=100*var/var.sum(); sk=Vc@Wt[:3].T
AI=['AI_OW','AI_OH','AI_derinlik','AI_hacim','AI_OI','AI_APalan','AI_APcevre']; AIv={a:np.array([float(R[d][a]) for d in DEN]) for a in AI}
T=pd.read_csv(B+'kohort393_43parametre.csv'); YA=pd.read_csv('../ormorjen-tr/etiket/denek_cinsiyet_yas_dicom.csv'); YA['yas']=YA.dicom_yas.str.extract(r'(\d+)').astype(float)
T=T.merge(YA[['denek','yas','dicom_cinsiyet']],on='denek'); T['E']=(T.dicom_cinsiyet=='M').astype(int); y=T.E.values
E=T[T.E==1]; K=T[T.E==0]
# 1 ortalama bicim
fig,ax=plt.subplots(1,2,figsize=(W_IN,2.7),gridspec_kw={'width_ratios':[1.7,1],'wspace':0.25})
for side in 'rl':
    idx=[AD.index(f'{b}-{side}') for b in ['d','mf','mso','fmo','ek','o','d']]; P=M[idx]
    ax[0].plot(P[:,0],P[:,2],'-',color='#5B92C8',lw=0.8,zorder=1)
    ax[0].scatter(P[:-1,0],P[:-1,2],s=22,facecolor='#1F4E79' if side=='r' else 'white',edgecolor='#1F4E79',lw=0.9,zorder=3)
    for j,b in enumerate(['d','mf','mso','fmo','ek','o']):
        off=(-14,-9) if b=='d' and side=='r' else ((4,-9) if b=='d' else (3,3)); ax[0].annotate(f'{b}-{side}',P[j,[0,2]],fontsize=8,xytext=off,textcoords='offset points')
ax[0].set_aspect('equal'); ax[0].set_xticks([]); ax[0].set_yticks([]); set_frame(ax[0],'none'); ax[0].margins(0.1); 
for side in 'rl':
    idx=[AD.index(f'{b}-{side}') for b in NOK]; ax[1].scatter(-M[idx,1],M[idx,2],s=22,facecolor='#1F4E79' if side=='r' else 'white',edgecolor='#1F4E79',lw=0.9,zorder=3)
for b in NOK:
    i=AD.index(f'{b}-r'); ax[1].annotate(b,(-M[i,1],M[i,2]),fontsize=8,xytext=(-12 if b=='fmo' else 4,3),textcoords='offset points')
ax[1].set_aspect('equal'); ax[1].set_xticks([]); ax[1].set_yticks([]); set_frame(ax[1],'none'); ax[1].margins(0.2); 
ax[0].set_title('Önden görünüm',loc='center'); ax[1].set_title('Sağdan görünüm (ön sağda)',loc='center'); panel_letter(ax[0],'a',dx=-0.02,dy=1.08); panel_letter(ax[1],'b',dx=-0.02,dy=1.08)
# Shows: Ortalama bicim: 12 landmarkin Procrustes ortalamasi, on (x-z) ve yan (y-z) gorunum; sag dolu, sol bos isaret. n=393.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. 393 bireyin arastirmaci tarafindan isaretlenen 12 landmarki dogrulanmis paketlerden alindi.
# 2. Tam GPA (merkezleme, centroid 1, yansimasiz dondurme).
# 3. Ortalama bicim LPS koordinatlarinda on (x-z) ve sag yan (y-z) izdusumle cizildi.
SAVE(fig,'sekil_ortalama_bicim.png',W_IN)
# 2 pca
fig,ax=plt.subplots(1,2,figsize=(W_IN,2.6),gridspec_kw={'width_ratios':[1,1.2],'wspace':0.38}); x=np.arange(1,11)
ax[0].bar(x,pay[:10],color=['#1F4E79']*3+['#9DC3E6']*7,width=0.7)
for i in range(3): ax[0].text(x[i],pay[i]+0.4,f'{pay[i]:.1f}'.replace('.',','),ha='center',fontsize=8)
ax[0].set_ylim(0,21); ax[0].set_xticks(x); ax[0].set_xlabel('Temel bileşen'); ax[0].set_ylabel('Açıklanan varyans (%)'); ax[0].set_title('PC1–PC3: %48,9')
ax[1].scatter(sk[:,0],sk[:,1],s=6,facecolor='#DDEBF7',edgecolor='#1F4E79',lw=0.5); ax[1].axhline(0,color='#B4D2EC',lw=0.5,zorder=0); ax[1].axvline(0,color='#B4D2EC',lw=0.5,zorder=0)
ax[1].set_xlabel(f'PC1 (%{pay[0]:.1f})'.replace('.',',')); ax[1].set_ylabel(f'PC2 (%{pay[1]:.1f})'.replace('.',',')); ax[1].set_title('Birey skorları (n=393)'); ax[1].margins(0.05); vf(ax[1])
panel_letter(ax[0],'a'); panel_letter(ax[1],'b')
# Shows: Temel bilesenler: (a) ilk 10 bilesenin varyans payi, (b) PC1-PC2 skor dagilimi. PC1-PC3 bicim varyansinin %48,9'unu aciklar; n=393.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi, eksende ondalik virgul.
# Methods:
# 1. Tam GPA sonrasi Procrustes koordinatlari; tekil deger ayrisimiyla temel bilesen analizi.
# 2. (a) ilk 10 bilesenin yuzde payi, (b) PC1 ve PC2 skorlari; cinsiyet kullanilmadi.
SAVE(fig,'sekil_pca.png',W_IN)
# 3 asimetri
adn={'AI_OW':'Genişlik','AI_OH':'Yükseklik','AI_derinlik':'Derinlik','AI_hacim':'Hacim','AI_OI':'Orbital\nindeks','AI_APalan':'Apertür\nalanı','AI_APcevre':'Apertür\nçevresi'}
anl={'AI_OW':1,'AI_OH':0,'AI_derinlik':1,'AI_hacim':0,'AI_OI':1,'AI_APalan':1,'AI_APcevre':1}
fig,ax=plt.subplots(figsize=(W_IN,2.8))
ax.boxplot([AIv[a] for a in AI],widths=0.55,patch_artist=True,medianprops=dict(color='#1F4E79',lw=1.4),boxprops=dict(facecolor='#DDEBF7',edgecolor='#1F4E79',lw=0.8),whiskerprops=dict(lw=0.8),capprops=dict(lw=0.8),flierprops=dict(marker='o',markersize=2.5,markerfacecolor='#DDEBF7',markeredgecolor='#2E5C8A',markeredgewidth=0.5))
ax.axhline(0,color='#1F4E79',lw=0.7,ls='--',zorder=0); ax.set_xticks(range(1,8)); ax.set_xticklabels([adn[a] for a in AI]); ax.set_ylabel('Asimetri indeksi (%)\n(+ sağ büyük, − sol büyük)'); ax.set_ylim(-15,15); ax.yaxis.set_major_formatter(virg)
for i,a in enumerate(AI,1):
    if anl[a]: ax.text(i,13.3,'*',ha='center',fontsize=10)
ax.set_title('Beş indekste yönlü asimetri var; yükseklik ve hacimde yok (n=393)')
# Shows: Isaretli asimetri indeksleri: kutu grafigi, 7 indeks, sifir cizgisi. Genislik, derinlik, apertur alani ve cevresinde sag, orbital indekste sol buyuk; yukseklik ve hacimde yonlu asimetri yok.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Her bireyde (sag - sol)/ortalama x 100, isaretli (n=393).
# 2. Yildiz: tek orneklem sinamasinda Bonferroni esigi (0,05/7) gecildi.
SAVE(fig,'sekil_asimetri.png',W_IN)
# 4 tps
def tps(src,dst):
    n_=len(src); U=lambda r:np.where(r>0,r**2*np.log(r+1e-300),0)
    Kk=U(np.linalg.norm(src[:,None]-src[None],axis=2)); Pp=np.c_[np.ones(n_),src]
    L=np.zeros((n_+3,n_+3)); L[:n_,:n_]=Kk; L[:n_,n_:]=Pp; L[n_:,:n_]=Pp.T; Yy=np.zeros((n_+3,2)); Yy[:n_]=dst; c=np.linalg.solve(L,Yy)
    return lambda q:U(np.linalg.norm(q[:,None]-src[None],axis=2))@c[:n_]+np.c_[np.ones(len(q)),q]@c[n_:]
sd=np.sqrt(var[:3]); pr=lambda S_:S_[:,[0,2]]; src=pr(M); lo,hi=src.min(0),src.max(0); pad=(hi-lo)*0.12
gx=np.linspace(lo[0]-pad[0],hi[0]+pad[0],25); gz=np.linspace(lo[1]-pad[1],hi[1]+pad[1],13)
fig,axs=plt.subplots(2,2,figsize=(W_IN,3.9),gridspec_kw={'hspace':0.28,'wspace':0.05})
for i,pc in enumerate((0,1)):
    for j,s in enumerate((-3,3)):
        dst=pr(M+s*sd[pc]*Wt[pc].reshape(M.shape)); f=tps(src,dst); a=axs[i,j]
        for xx in gx: q=f(np.c_[np.full(gz.size,xx),gz]); a.plot(q[:,0],q[:,1],color='#6FA1D2',lw=0.45)
        for zz in gz: q=f(np.c_[gx,np.full(gx.size,zz)]); a.plot(q[:,0],q[:,1],color='#6FA1D2',lw=0.45)
        a.scatter(src[:,0],src[:,1],s=14,facecolor='#DDEBF7',edgecolor='#3A75AE',lw=0.7,zorder=3); a.scatter(dst[:,0],dst[:,1],s=12,color='#1F4E79',zorder=4)
        a.set_aspect('equal'); a.set_xticks([]); a.set_yticks([]); set_frame(a,'none'); a.set_title(f'PC{pc+1}, {s:+d} SS'.replace('-','−'))
fig.text(0.5,0.02,'Boş halka: ortalama biçim · siyah nokta: uç biçim · önden görünüm (sol orbita izleyicinin sağında)',ha='center',fontsize=8)
# Shows: Ince plaka spline: PC1 ve PC2 boyunca ortalama bicimden -3 ve +3 SS uca deformasyon izgarasi, on gorunum; gri halka ortalama, siyah nokta uc bicim.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Tam GPA ve temel bilesen analizi; PC1, PC2 icin ortalama +-3 SS uc bicimler.
# 2. Ortalamadan uca ince plaka spline donusumu on (x-z) izdusumde duzgun izgaraya uygulandi.
SAVE(fig,'sekil_ince_plaka_spline.png',W_IN)
# 5 kutu
dv=[('hacimK_sag','Hacim sağ (cm³)'),('hacimK_sol','Hacim sol (cm³)'),('OW_sag','Genişlik sağ (mm)'),('OW_sol','Genişlik sol (mm)'),('BOW_ek','Biorbital ek–ek (mm)'),('BOW_fmo','Biorbital fmo–fmo (mm)'),('centroid','Centroid büyüklüğü'),('kal_sup_sol','Superior kenar kalınlığı sol (mm)')]
fig,ax=plt.subplots(2,4,figsize=(6.1,4.4))
for a,(c,t),L in zip(ax.ravel(),dv,'abcdefgh'):
    b=a.boxplot([K[c].dropna(),E[c].dropna()],widths=.55,patch_artist=True,medianprops=dict(color='#1F4E79',lw=1.4),flierprops=dict(marker='o',ms=2.5,mfc='#BDD7EE',mec='#1F4E79'))
    b['boxes'][0].set(facecolor='#F8CBAD',edgecolor='#C55A11'); b['boxes'][1].set(facecolor='#84B0DA',edgecolor='#1F4E79')
    a.set_xticks([1,2]); a.set_xticklabels(['K','E']); a.yaxis.set_major_formatter(virg); a.set_title(t.replace(' (','\n('),fontsize=8.5); panel_letter(a,L)
fig.tight_layout(w_pad=0.6)
# Shows: Cinsiyete gore sekiz parametre: kutu grafikleri, kadin (K, beyaz) ve erkek (E, gri). Hacim, genislik, biorbital ve centroid erkekte buyuk; superior kenar kalinligi kadinda buyuk.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. 393 bireyin arastirmaci olcumleri; cinsiyet DICOM basligindan.
# 2. Kutu ceyrekler, kalin cizgi ortanca, biyiklar 1,5 x CAA.
SAVE(fig,'sekil_cinsiyet_kutu.png',W_IN)
# 6 roc, skor, posterior
H=['hacimK_sol','OW_sol','kal_sup_sol','kal_inf_sol','APalan_sol','OH_sag']
pl=cross_val_predict(LDA(),T[H].values,y,cv=LeaveOneOut(),method='predict_proba')[:,1]
fig,ax=plt.subplots(figsize=(3.5,4.2))
_lr=np.load(B+'loo_olasilik_LR.npy'); assert (_lr[:,0]==y).all()
for (lab,s,st,cl) in [('Çok değişkenli diskriminant (6 değişken)',pl,'-','#1F4E79'),('Lojistik regresyon (7 değişken)',_lr[:,1],'-','#E07B39'),('Hacim sol',T.hacimK_sol.values,'--','#1F4E79'),('Genişlik sol',T.OW_sol.values,'-.','#1F4E79'),('Biorbital ek–ek',T.BOW_ek.values,':','#1F4E79')]:
    f_,t_,_=roc_curve(y,s); ax.plot(f_,t_,cl,ls=st,lw=1.2,label=f'{lab}; EAA {roc_auc_score(y,s):.2f}'.replace('.',','))
ax.plot([0,1],[0,1],color='#6FA1D2',lw=.8); ax.set_xlabel('1 − özgüllük'); ax.set_ylabel('Duyarlılık'); vf(ax); ax.margins(0.02); ax.legend(loc='upper center',bbox_to_anchor=(0.45,-0.2),fontsize=8,frameon=False)
# Shows: ROC egrileri: 1-ozgulluk yatay, duyarlilik dikey; diskriminant (LOO) EAA 0,89, lojistik regresyon (LOO) 0,89, hacim sol 0,86, genislik sol 0,81, biorbital 0,79.
# Changed: lojistik regresyon (LOO) egrisi turuncu eklendi.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Tek olculerde ham deger, cok degiskenli modellerde (diskriminant ve lojistik regresyon) leave-one-out olasilik.
SAVE(fig,'sekil_roc.png',3.5)
sc=LDA().fit(T[H].values,y).transform(T[H].values).ravel()
fig,ax=plt.subplots(figsize=(3.5,2.6)); bins=np.linspace(sc.min(),sc.max(),30)
ax.hist(sc[y==0],bins=bins,histtype='step',color='#E07B39',lw=1.4,label='Kadın'); ax.hist(sc[y==1],bins=bins,color='#84B0DA',alpha=.8,label='Erkek',edgecolor='#1F4E79',lw=.4)
ax.axvline(0,color='#E07B39',ls='--',lw=.9); ax.set_xlabel('Diskriminant skoru'); ax.set_ylabel('Birey sayısı'); vf(ax); ax.legend(frameon=False)
# Shows: Diskriminant skoru dagilimi: histogram, kadin (cizgi) ve erkek (gri); kesim noktasi (0) cevresinde kismi ortusme.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Asamali diskriminant analizinin 6 degiskeniyle tum orneklemde kurulan fonksiyonun skorlari.
SAVE(fig,'sekil_diskriminant_skor.png',3.5)
fig,ax=plt.subplots(figsize=(3.5,2.6)); bins=np.linspace(0,1,21)
ax.hist(pl[y==0],bins=bins,histtype='step',color='#E07B39',lw=1.4,label='Kadın'); ax.hist(pl[y==1],bins=bins,color='#84B0DA',edgecolor='#1F4E79',lw=.4,alpha=.8,label='Erkek')
for v_ in (.05,.95): ax.axvline(v_,color='#E07B39',ls=':',lw=.9)
ax.set_xlabel('Erkek olma olasılığı (LOO)'); ax.set_ylabel('Birey sayısı'); vf(ax); ax.legend(frameon=False,fontsize=8)
# Shows: Diskriminant fonksiyonunun leave-one-out erkek olasiligi: histogram, kadin ve erkek; noktali cizgiler 0,05 ve 0,95.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Asamali diskriminant analizinin 6 degiskeniyle leave-one-out posterior olasilik.
SAVE(fig,'sekil_posterior.png',3.5)
# 7 pca cinsiyet
fig,ax=plt.subplots(figsize=(3.5,3.2))
ax.scatter(K.PC1,K.PC3,s=9,facecolors='none',edgecolors='#E07B39',lw=.6,label='Kadın'); ax.scatter(E.PC1,E.PC3,s=9,c='#3A75AE',marker='^',lw=0,label='Erkek')
ax.set_xlabel('PC1 (%18,1)'); ax.set_ylabel('PC3 (%13,4)'); vf(ax); ax.legend(frameon=False,fontsize=8); ax.margins(0.04)
# Shows: Bicim uzayi: PC1 yatay, PC3 dikey; kadin (bos daire) ve erkek (gri ucgen). Cinsiyetler en cok PC3 boyunca ayrisiyor.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. 0CG Procrustes ve temel bilesen skorlari.
SAVE(fig,'sekil_pca_cinsiyet.png',3.5)
# 8 etki
H1=pd.read_csv(B+'tez_H1_cinsiyet_karsilastirma.csv'); H1=H1[~H1.degisken.str.startswith(('AI_','PC'))].iloc[::-1]
ADN={'OW':'Genişlik','OH':'Yükseklik','derinlik':'Derinlik','hacimK':'Hacim','OI':'Orbital indeks','APalan':'Apertür alanı','APcevre':'Apertür çevresi','kal_sup':'Kalınlık, superior','kal_inf':'Kalınlık, inferior','kal_med':'Kalınlık, medial','kal_lat':'Kalınlık, lateral'}
def adf(c):
    for s,t in (('_sag',' sağ'),('_sol',' sol')):
        if c.endswith(s): return ADN[c[:-4]]+t
    return {'IOD_mf':'İnterorbital mf–mf','IOD_d':'İnterorbital d–d','BOW_ek':'Biorbital ek–ek','BOW_fmo':'Biorbital fmo–fmo','centroid':'Centroid büyüklüğü'}[c]
fig,ax=plt.subplots(figsize=(6.1,6.6)); yy=np.arange(len(H1))
ax.errorbar(H1.cohen_d,yy,xerr=[H1.cohen_d-H1.d_GA_alt,H1.d_GA_ust-H1.cohen_d],fmt='none',ecolor='#1F4E79',lw=.9,capsize=2)
an=(H1.p_BH<0.05).values; ax.scatter(H1.cohen_d[an],yy[an],c='#1F4E79',s=18,zorder=3,label='BH q < 0,05'); ax.scatter(H1.cohen_d[~an],yy[~an],facecolors='#F8CBAD',edgecolors='#C55A11',s=18,zorder=3,label='Anlamlı değil')
ax.axvline(0,color='#4A84BD',lw=.8); ax.set_yticks(yy); ax.set_yticklabels([adf(c) for c in H1.degisken]); ax.set_xlabel('Cohen d (%95 GA); pozitif değer erkekte büyük'); ax.xaxis.set_major_formatter(virg)
ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(0.45,-0.08),ncol=2); ax.margins(y=0.02)
# Shows: Cinsiyet farkinin etki buyuklugu: orman grafigi, Cohen d yatay, 27 parametre dikey. En buyuk etki hacimde; inferior, medial, lateral kalinlik anlamli degil.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Cohen d havuzlanmis SS ile, %95 GA normal yaklasimla (0CK); dolu daire BH q<0,05.
SAVE(fig,'sekil_etki_buyuklugu.png',W_IN)
# 9 literatur
LR_=pd.read_csv('literatur_kesim_dogrulugu_393.csv'); LR_=LR_[~LR_.kaynak.str.startswith('Scendoni')].reset_index(drop=True); D2=LR_.copy(); D2['et2']=(D2.kaynak.str.replace(r' \(\d+\)','',regex=True)+' – '+D2.olcum).str.replace(' ve ark.','',regex=False).str.replace(' (iki orbitanın yarısı)','',regex=False)
D2=D2.sort_values('toplam'); fig,ax=plt.subplots(figsize=(3.3,7.0)); yy=np.arange(len(D2))
ax.scatter(D2.erkek_dogru,yy,marker='^',c='#3A75AE',s=14,label='Erkek'); ax.scatter(D2.kadin_dogru,yy,marker='o',facecolors='#F8CBAD',edgecolors='#C55A11',s=14,label='Kadın'); ax.scatter(D2.toplam,yy,marker='s',c='#1F4E79',s=14,label='Toplam')
ax.axvline(50,color='#6FA1D2',lw=.8,ls=':'); ax.axvline(80.9,color='#1F4E79',lw=.8,ls='--',label='Bu çalışma (%80,9)')
ax.set_yticks(yy); ax.set_yticklabels(D2.et2,fontsize=8); ax.set_xlabel('Doğru sınıflanan (%)'); ax.set_xlim(-2,102); ax.xaxis.set_major_formatter(virg); ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(0.35,-0.06),ncol=2,fontsize=8)
# Shows: Yayimlanmis olcutlerin bu orneklemde dogrulugu: nokta grafigi, 29 olcut; erkek, kadin, toplam. Toplam %38,9-73,5, bu calismanin %80,9'unun altinda.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Genel Bilgiler Tablo 2.8 ve Can 2022 ortalamalari; kesim iki ortalamanin orta noktasi (Can 2022'de yayimlanmis fonksiyon).
SAVE(fig,'sekil_literatur_dogruluk.png',W_IN)
# 10 cinsiyet bicim
P=pd.read_csv(B+'p39_procrustes_koordinat.csv'); P=P.set_index(P.columns[0]).loc[T.denek]; Yp=P.values.reshape(len(P),12,3)
mE=Yp[y==1].mean(0); mK=Yp[y==0].mean(0); mO=Yp.mean(0); lm=[c.rsplit('_',1)[0] for c in P.columns[::3]]; f3=3; pE=mO+f3*(mE-mO); pK=mO+f3*(mK-mO)
fig,ax=plt.subplots(figsize=(6.1,3.6))
for i,nm in enumerate(lm): ax.annotate('',xy=(pE[i,0],pE[i,2]),xytext=(pK[i,0],pK[i,2]),arrowprops=dict(arrowstyle='->',lw=.7,color='#1F4E79'))
ax.scatter(pK[:,0],pK[:,2],facecolors='#F8CBAD',edgecolors='#C55A11',s=22,zorder=3,label='Kadın ortalaması'); ax.scatter(pE[:,0],pE[:,2],c='#2F6699',marker='^',s=22,zorder=3,label='Erkek ortalaması')
cx=mO[:,0].mean(); cz=mO[:,2].mean()
for i,nm in enumerate(lm):
    dx,dz=mO[i,0]-cx,mO[i,2]-cz; r=np.hypot(dx,dz); ax.text(pE[i,0]+0.035*dx/r,pE[i,2]+0.035*dz/r,nm,fontsize=7.5,ha='center',va='center')
ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([]); set_frame(ax,'none'); ax.margins(0.12); ax.legend(frameon=False,loc='upper center',ncol=2,fontsize=8,bbox_to_anchor=(0.5,0.0))
# Shows: Kadin ve erkek ortalama bicimi, onden: oklar kadindan erkege yer degisimi (3 kat buyutulmus); en buyuk kayma dacryon ve maksillofrontalede.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. 0CG Procrustes koordinatlari; cinsiyet ortalamalari; sapma 3 kat buyutuldu; LPS x-z izdusum.
SAVE(fig,'sekil_cinsiyet_bicim.png',W_IN)
# 11 allometri
Xc=np.column_stack([np.ones(len(y)),np.log(T.centroid)]); Yf=P.values; beta=np.linalg.lstsq(Xc,Yf,rcond=None)[0][1]; reg=(Yf-Yf.mean(0))@beta/np.linalg.norm(beta)
fig,ax=plt.subplots(figsize=(3.5,3.0))
ax.scatter(np.log(T.centroid[y==0]),reg[y==0],s=8,facecolors='none',edgecolors='#E07B39',lw=.5,label='Kadın'); ax.scatter(np.log(T.centroid[y==1]),reg[y==1],s=8,c='#3A75AE',marker='^',lw=0,label='Erkek')
ax.set_xlabel('log(centroid büyüklüğü)'); ax.set_ylabel('Biçimin büyüklüğe\nregresyon skoru'); vf(ax); ax.legend(frameon=False,fontsize=8); ax.margins(0.04)
# Shows: Allometri: log centroid yatay, regresyon skoru dikey; kadin ve erkek. Buyukluk bicim varyansinin %5,2'sini aciklar.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Procrustes koordinatlarinin log centroid buyuklugune cok degiskenli regresyonu; skor = regresyon vektorune izdusum.
SAVE(fig,'sekil_allometri.png',3.5)
# 12 sag-sol
S_=[('OW','Genişlik (mm)'),('derinlik','Derinlik (mm)'),('hacimK','Hacim (cm³)'),('APcevre','Apertür çevresi (mm)')]
fig,ax=plt.subplots(1,4,figsize=(6.1,2.4))
for a,(c,t),L in zip(ax,S_,'abcd'):
    dfr=T[c+'_sag']-T[c+'_sol']; a.boxplot([dfr],widths=.5,medianprops=dict(color='#1F4E79'),flierprops=dict(marker='o',ms=2,mfc='#BDD7EE',mec='#1F4E79')); a.axhline(0,color='#E07B39',ls='--',lw=.9)
    a.set_xticks([]); a.set_title(t,fontsize=8.5); a.yaxis.set_major_formatter(virg); panel_letter(a,L)
ax[0].set_ylabel('Sağ − sol'); fig.tight_layout()
# Shows: Sag-sol fark: kutu grafikleri, dort parametre; sifir cizgisi simetri.
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Her bireyde sag eksi sol; 393 birey.
SAVE(fig,'sekil_sag_sol_fark.png',W_IN)
# 13 yas
fig,ax=plt.subplots(1,2,figsize=(6.1,2.8))
for a,(c,t),L in zip(ax,[('hacimK_ort','Hacim (cm³)'),('kal_lat_ort','Lateral kenar kalınlığı (mm)')],'ab'):
    a.scatter(T.yas[T.E==0],T[c][T.E==0],s=7,facecolors='none',edgecolors='#E07B39',lw=.5,label='Kadın'); a.scatter(T.yas[T.E==1],T[c][T.E==1],s=7,c='#3A75AE',marker='^',lw=0,label='Erkek')
    for g,ls in ((0,'--'),(1,'-')):
        bb=np.polyfit(T.yas[T.E==g],T[c][T.E==g],1); xx=np.array([18,65]); a.plot(xx,np.polyval(bb,xx),color=('#C55A11' if g==0 else '#1F4E79'),ls=ls,lw=1.2)
    a.set_xlabel('Yaş (yıl)'); a.set_ylabel(t); vf(a); panel_letter(a,L)
fig.legend(*ax[0].get_legend_handles_labels(),loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(0.5,1.06)); fig.tight_layout()
# Shows: Yas ile hacim (a) ve lateral kenar kalinligi (b): sacilim; kadin ve erkek dogrulari. Hacim yasla artiyor (r=0,16), lateral kalinlik azaliyor (r=-0,40).
# Changed: mavi-turuncu palet (erkek mavi, kadin turuncu; arastirmaci istegi 2026-12-23); 800 dpi.
# Methods:
# 1. Yas ve cinsiyet DICOM basligindan; iki olculu parametrelerde sag-sol ortalamasi; her cinsiyette en kucuk kareler dogrusu.
SAVE(fig,'sekil_yas.png',W_IN)
from PIL import Image
for f in sorted(os.listdir('.')):
    if f.startswith('sekil_') and f.endswith('.png'): print(f, Image.open(f).info.get('dpi'))