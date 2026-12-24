import os, json, numpy as np
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError): check_figure = lambda *a, **k: {}; apply_figure_style=lambda **k: None
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter
from PIL import Image
DPI=800; NV='#1F4E79'; BL='#2E75B6'; LB='#9DC3E6'; OR='#E07B39'; ORD='#C55A11'; ORA='#F8CBAD'; GR='#7F7F7F'
apply_figure_style(sizes=(10,9,8)); plt.rcParams.update({'font.family':'Liberation Serif','mathtext.fontset':'dejavuserif','savefig.dpi':DPI})
virg=FuncFormatter(lambda v,p: (f'{v:g}').replace('.',',').replace('-','−'))
OUT='genel_sekil/'
def SAVE(fig,ad,w):
    fig.savefig(OUT+ad,dpi=DPI); r=check_figure(fig,OUT+ad,final_width_in=w,min_pt=8,pictures=False); plt.close(fig)

# ---------- 2.1 DVI asamalari ----------
A=[('Aşama 1 — Felaket sahası',['Olay yerinin suç yeri gibi işleme alınması','Kalıntıların ve kişisel eşyaların aranması, toplanması','Her kalıntıya benzersiz referans numarası verilmesi','Konumun GPS ile haritalanması, fotoğraflanması','Delil zinciri ve çapraz bulaşmanın önlenmesi']),
('Aşama 2 — Ölüm sonrası (PM) veri toplama',['Otopsi; ölüm nedeni ve zamanı','Adli antropolojik biyolojik profil (cinsiyet, yaş, boy, köken)','Parmak izi alınması; adli odontolojik inceleme','Tıbbi görüntüleme ve DNA örneklemesi','Verilerin pembe INTERPOL PM formuna işlenmesi']),
('Aşama 3 — Ölüm öncesi (AM) veri toplama',['Ailelerle görüşme; kayıp kişi bilgilerinin derlenmesi','Tıbbi kayıtlar: ameliyat, kırık, implant','Diş hekimi kayıtları ve röntgenleri; parmak izi kayıtları','Ayırt edici özellikler; aileden referans DNA örneği','Verilerin sarı INTERPOL AM formuna işlenmesi']),
('Aşama 4 — Uzlaştırma',['PM ve AM verilerinin karşılaştırılması','En az bir birincil yöntemde kesin eşleşme aranması','Dosyaların kalite güvence denetiminden geçirilmesi','Kimliklendirme Kurulu; karşılaştırma raporu ve belgesi','Ölüm belgesi ve kalıntıların aileye teslimi']),
('Aşama 5 — Faaliyetlerin gözden geçirilmesi ve hazırlık',['Günlük performans değerlendirmeleri','Tarafsız bir üye tarafından genel operasyon değerlendirmesi','Öğrenilen derslerin paylaşılması ve planların güncellenmesi'])]
fig=plt.figure(figsize=(6.1,8.3)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,6.1); ax.set_ylim(0,8.3); ax.axis('off')
y=8.22; X0,W=0.05,5.55; gap=0.2; LH=0.205
pos=[]
for k,(t,items) in enumerate(A):
    h=0.36+LH*len(items)+0.1
    ax.add_patch(FancyBboxPatch((X0,y-h),W,h,boxstyle='round,pad=0,rounding_size=0.06',fc='#EAF2FA',ec=NV,lw=1.0))
    ax.add_patch(FancyBboxPatch((X0,y-0.34),W,0.34,boxstyle='round,pad=0,rounding_size=0.06',fc=NV,ec=NV,lw=1.0))
    ax.text(X0+0.12,y-0.17,t,color='white',fontsize=10,fontweight='bold',va='center')
    for i,s in enumerate(items): ax.text(X0+0.2,y-0.36-0.06-LH*(i+0.5),'•  '+s,fontsize=9,va='center')
    pos.append((y,y-h)); 
    if k<4: ax.annotate('',xy=(X0+W/2,y-h-gap),xytext=(X0+W/2,y-h),arrowprops=dict(arrowstyle='-|>',color=NV,lw=1.1,shrinkA=0,shrinkB=0))
    y=y-h-gap
ya,yb=(pos[1][0]+pos[1][1])/2,(pos[2][0]+pos[2][1])/2; xr=X0+W
ax.plot([xr,xr+0.18,xr+0.18,xr],[ya,ya,yb,yb],color=OR,lw=1.1,ls='--')
ax.text(xr+0.27,(ya+yb)/2,'eş zamanlı',rotation=90,va='center',ha='center',fontsize=9,color=ORD)
# Shows: INTERPOL DVI bes asamasi akis semasi. Methods: 1. Asama ve maddeler eski Sekil 2.1 metninden aynen alindi. 2. 6,1 inc genislikte, 9-10 pt yazi.
SAVE(fig,'Sekil_2_1.png',6.1)

# ---------- 2.14 Procrustes ----------
import pandas as pd
D=pd.read_csv('Landmark_koordinat_393.csv').iloc[:3]
AD=['d-r','mf-r','fmo-r','ek-r','mso-r','o-r','d-l','mf-l','fmo-l','ek-l','mso-l','o-l']
X=np.stack([np.stack([D[[f'{a}_x',f'{a}_y',f'{a}_z']].values[i] for a in AD]) for i in range(3)])
def gpa(X):
    Y=np.array([x-x.mean(0) for x in X]); Y=np.array([y/np.linalg.norm(y) for y in Y]); M=Y[0]
    for _ in range(20):
        Z=[]
        for y in Y:
            u,s,vt=np.linalg.svd(y.T@M); R=u@vt
            if np.linalg.det(R)<0: u[:,-1]*=-1; R=u@vt
            Z.append(y@R)
        Y=np.array(Z); M2=Y.mean(0); M2/=np.linalg.norm(M2)
        if np.allclose(M,M2,atol=1e-10): break
        M=M2
    return Y,M
Y,M=gpa(X)
# on gorunum: mean'in x-z duzlemine yakin hizala
C=[NV,OR,LB]; MK=['o','s','^']
fig,ax=plt.subplots(1,2,figsize=(6.1,2.9),gridspec_kw={'wspace':0.35})
for i in range(3):
    ax[0].scatter(X[i][:,0],X[i][:,2],s=16,color=C[i],marker=MK[i],label=f'Olgu {i+1}',edgecolor='white',lw=0.3)
    ax[1].scatter(Y[i][:,0],Y[i][:,2],s=16,color=C[i],marker=MK[i],edgecolor='white',lw=0.3)
ax[1].scatter(M[:,0],M[:,2],s=55,facecolor='none',edgecolor='black',lw=0.9,label='Ortalama biçim')
ax[0].set_xlabel('x (mm)'); ax[0].set_ylabel('z (mm)'); ax[1].set_xlabel('x (birimsiz)'); ax[1].set_ylabel('z (birimsiz)')
ax[0].set_title('Ham koordinatlar (önden)',fontsize=9); ax[1].set_title('Procrustes çakıştırması sonrası',fontsize=9)
for a,L in zip(ax,'ab'): a.xaxis.set_major_formatter(virg); a.yaxis.set_major_formatter(virg); a.margins(0.06); panel_letter(a,L)
h=[Line2D([],[],ls='',marker=MK[i],color=C[i],label=f'Olgu {i+1}') for i in range(3)]+[Line2D([],[],ls='',marker='o',mfc='none',mec='black',ms=7,label='Ortalama biçim')]
fig.subplots_adjust(bottom=0.27)
fig.legend(handles=h,loc='lower center',ncol=4,frameon=False,bbox_to_anchor=(0.5,0.0))
SAVE(fig,'Sekil_2_14.png',6.1)

# ---------- 2.15 ----------
R=[('DSP, kalça kemiği, dünya geneli','P',99.6,None,'99,6'),('DSP2, kalça kemiği, İspanyol','P',97.7,98.9,'97,7–98,9'),('Phenice, pubis, doğrulama çalışması','P',96.6,None,'96,6'),('Phenice, pubis, özgün çalışma','P',96.0,None,'96,0'),('Klales revize yöntemi, pubis','P',92.7,None,'92,7'),('Büyük siyatik çentik, 2B biçim analizi','P',82.8,None,'82,8'),('Büyük siyatik çentik, görsel puanlama','P',58.0,82.4,'58,0–82,4'),
('3B BT morfolojik puanlama, Türk','K',91.8,92.9,'91,8–92,9'),('Kraniyometrik DFA, Tayland','K',90.6,None,'90,6'),('Walker puanlaması, özgün çalışma','K',88.0,None,'88,0'),('Kraniyometrik DFA, BT, Türk','K',87.0,87.5,'87,0–87,5'),('Walker puanlaması, İtalyan doğrulaması','K',56.0,96.0,'56,0–96,0'),
('Çok değişkenli DFA, 3B BT, Suudi','O',92.1,None,'92,1'),('Makine öğrenmesi, BT, Türk','O',83.0,85.0,'83,0–85,0'),('Geometrik morfometri, Boşnak','O',80.6,82.0,'80,6–82,0'),('Çok değişkenli DFA, Türk','O',77.0,None,'77,0'),('Çok değişkenli DFA, Hırvat','O',73.5,None,'73,5'),('Tek değişkenli DFA, Türk','O',63.5,76.5,'63,5–76,5'),
('Talokrural eklem, makine öğrenmesi, Türk','T',92.0,None,'92,0'),('Humerus/femur başı çapı, BT, Fin','T',92.0,None,'>92'),('El kemikleri, makine öğrenmesi, MRG, Türk','T',88.0,None,'88,0'),('Mandibular kanin indeksi','D',72.5,None,'72,5'),('Amelogenin (AMELX/AMELY)','M',100.0,None,'~100')]
G={'P':('Pelvis','o'),'K':('Kranium','s'),'O':('Orbita','D'),'T':('Postkraniyal','^'),'D':('Diş','v'),'M':('Moleküler','P')}
plt.rcParams['savefig.bbox']='standard'
fig,ax=plt.subplots(figsize=(6.1,6.8)); n=len(R); fig.subplots_adjust(left=0.44,right=0.98,top=0.99,bottom=0.15)
for i,(lab,gk,a,b,txt) in enumerate(R):
    yy=n-1-i; c=OR if gk=='O' else NV; mk=G[gk][1]
    if b is not None:
        ax.plot([a,b],[yy,yy],color=c,lw=1.6); ax.plot([a,b],[yy,yy],ls='',marker=mk,ms=6,mfc='white',mec=c,mew=1.3); xe=b
    else: ax.plot(a,yy,ls='',marker=mk,ms=6.5,color=c); xe=a
    ax.text(xe+1.0,yy,txt,va='center',fontsize=8)
ax.set_yticks(range(n)); ax.set_yticklabels([r[0] for r in R][::-1],fontsize=8.5)
ax.set_xlim(50,106); ax.set_ylim(-0.7,n-0.3); ax.set_xticks(range(50,101,10)); ax.grid(axis='x',color='#D9D9D9',lw=0.6); ax.set_axisbelow(True)
ax.set_xlabel('Cinsiyeti doğru sınıflama oranı (%)')
h=[Line2D([],[],ls='',marker=G[k][1],color=(OR if k=='O' else NV),ms=6,label=G[k][0]) for k in G]+[Line2D([],[],ls='-',marker='o',mfc='white',mec=NV,color=NV,label='Aralık bildiren çalışma')]
fig.legend(handles=h,loc='lower center',ncol=4,frameon=False,bbox_to_anchor=(0.55,0.0))
SAVE(fig,'Sekil_2_15.png',6.1)

# ---------- 2.16 ----------
R2=[('Pelvis — morfoskopik özellikler','M',78.2,89.1),('Pelvis — morfoskopik, ikinci çalışma','M',97.5,99.0),('Kranium — morfoskopik','M',93.8,94.7),('Humerus — diyafiz ölçümleri','E',97.3,None),('Femur — diyafiz ölçümleri','E',94.8,None),('Tibia — diyafiz ölçümleri','E',94.7,None),('Femur ve tibia — çok değişkenli','E',91.5,93.4),('Skapula ve klavikula','E',84.9,91.4),('Metakarpaller','E',83.7,89.7),('Metatarsaller','E',80.5,90.1),('Talus — çok değişkenli','E',90.0,96.5),('Kalkaneus — çok değişkenli','E',82.9,87.5),('Vertebra (T1)','E',90.0,None),('Proksimal femur (Purkait üçgeni)','E',78.3,None),('Foramen magnum ve oksipital kondil','E',74.0,None),('Molar dişler','T',93.0,None),('Tek köklü diş kökleri','T',58.6,90.0),('Kranium — 3B geometrik morfometri','G',71.7,96.7),('Kranial uzaklık ve açılar — çok değişkenli','G',95.0,None),('Mandibula — geometrik morfometri','G',85.7,None),('Kraniyofasiyal bölge — GM','G',83.1,None),('Lateral kranial özellikler — GM','G',75.8,94.6),('Damak — geometrik morfometri','G',68.9,None)]
G2={'M':('Morfoskopik','o',NV,True),'E':('Metrik (ölçüme dayalı)','s',BL,False),'G':('Geometrik morfometri','^',OR,True),'T':('Diş ölçümleri','D',ORD,False)}
fig,ax=plt.subplots(figsize=(6.1,6.4)); n=len(R2); fig.subplots_adjust(left=0.46,right=0.98,top=0.99,bottom=0.13)
for i,(lab,gk,a,b) in enumerate(R2):
    yy=n-1-i; nm,mk,c,fill=G2[gk]; kw=dict(ls='',marker=mk,ms=6,mec=c,mew=1.2,mfc=(c if fill else 'white'))
    if b is not None: ax.plot([a,b],[yy,yy],color=c,lw=1.2,zorder=1); ax.plot([a,b],[yy,yy],zorder=2,**kw)
    else: ax.plot(a,yy,zorder=2,**kw)
ax.set_yticks(range(n)); ax.set_yticklabels([r[0] for r in R2][::-1],fontsize=8.5)
ax.set_xlim(50,101); ax.set_ylim(-0.7,n-0.3); ax.grid(axis='x',color='#D9D9D9',lw=0.6); ax.set_axisbelow(True); ax.set_xlabel('Doğru sınıflama oranı (%)')
h=[Line2D([],[],ls='',marker=v[1],ms=6,mec=v[2],mfc=(v[2] if v[3] else 'white'),mew=1.2,label=v[0]) for v in G2.values()]
fig.legend(handles=h,loc='lower center',ncol=2,frameon=False,bbox_to_anchor=(0.6,0.0))
SAVE(fig,'Sekil_2_16.png',6.1)
plt.rcParams['savefig.bbox']='tight'

# ---------- 2.17 ----------
B=[('Bimalar genişlik',[('Hatay, Türkiye',76.5,1)]),('Biorbital genişlik',[('ABD',78.0,0),('Hatay, Türkiye',73.0,1),('Hırvatistan',72.5,0),('Kuzey Hindistan',67.9,0)]),
('Orbital genişlik',[('Güney Hindistan',74.3,0),('Hırvatistan',73.5,0),('Türkiye (İzmir)',67.9,1),('Hatay, Türkiye',67.5,1),('Kuzey Hindistan',62.5,0),('ABD (Sahra altı kökenli)',53.0,0)]),
('Bizigomaksiller genişlik',[('Gujarat, Hindistan',70.4,0),('Hırvatistan',66.0,0),('Hatay, Türkiye',64.5,1),('Ürdün',56.2,0)]),('İnterorbital genişlik',[('Hatay, Türkiye',63.5,1),('Kuzey Hindistan',58.9,0),('Hırvatistan',57.0,0)])]
rows=[]; 
for t,L in B:
    rows.append((t,None,None))
    for r in L: rows.append(r)
fig,ax=plt.subplots(figsize=(6.1,5.6)); n=len(rows); lbl=[]
for i,r in enumerate(rows):
    yy=n-1-i
    if r[1] is None: ax.text(50.3,yy,r[0],fontweight='bold',va='center',fontsize=9); lbl.append(''); continue
    tr=r[2]==1; c=OR if tr else NV
    ax.plot([50,r[1]],[yy,yy],color='#BFBFBF',lw=0.8,zorder=1)
    ax.plot(r[1],yy,ls='',marker='D' if tr else 'o',ms=7 if tr else 6,mfc=c if tr else 'white',mec=c,mew=1.3,zorder=2)
    ax.text(r[1]+0.6,yy,f'{r[1]:.1f}'.replace('.',','),va='center',fontsize=8.5,fontweight='bold' if tr else 'normal')
    lbl.append(r[0])
ax.set_yticks(range(n)); ax.set_yticklabels(lbl[::-1],fontsize=8.5)
for t,yl in zip(ax.get_yticklabels(),rows[::-1]):
    if yl[2]==1: t.set_fontweight('bold')
ax.set_xlim(50,81); ax.set_ylim(-0.7,n-0.3); ax.grid(axis='x',color='#D9D9D9',lw=0.6); ax.set_axisbelow(True); ax.set_xlabel('Cinsiyeti doğru sınıflama oranı (%)')
h=[Line2D([],[],ls='',marker='D',ms=7,color=OR,label='Türk örneklemi'),Line2D([],[],ls='',marker='o',ms=6,mfc='white',mec=NV,mew=1.3,label='Diğer popülasyonlar')]
fig.legend(handles=h,loc='lower center',ncol=2,frameon=False,bbox_to_anchor=(0.55,-0.05))
SAVE(fig,'Sekil_2_17.png',6.1)

# ---------- 2.18 ----------
alg=['LR','DT','KNN','LDA','NB','RFC']
V={'Orbita, BT (n=300)':[83,83,83,85,83,85],'El, MRG (n=120)':[83,None,88,79,79,79],'Talokrural eklem, DG (n=300)':[82,87,83,82,80,92]}
st={'Orbita, BT (n=300)':('o',OR,0.28),'El, MRG (n=120)':('s',NV,0),'Talokrural eklem, DG (n=300)':('D',BL,-0.28)}
fig,ax=plt.subplots(figsize=(6.1,3.6))
for j,a in enumerate(alg):
    y0=len(alg)-1-j; vals=[v[j] for v in V.values() if v[j] is not None]
    ax.plot([min(vals),max(vals)],[y0,y0],color='#D9D9D9',lw=7,solid_capstyle='round',zorder=1)
    for k,(nm,v) in enumerate(V.items()):
        if v[j] is None: continue
        mk,c,dy=st[nm]; ax.plot(v[j],y0+dy,ls='',marker=mk,ms=7,color=c,zorder=3)
        ax.annotate(str(v[j]),(v[j],y0+dy),xytext=(6,0),textcoords='offset points',va='center',fontsize=8.5,color='black',bbox=dict(fc='white',ec='none',pad=0.3))
ax.set_yticks(range(len(alg))); ax.set_yticklabels(alg[::-1]); ax.set_xlim(76,94); ax.set_ylim(-0.6,len(alg)-0.4)
ax.grid(axis='x',color='#E3E3E3',lw=0.6); ax.set_axisbelow(True); ax.set_xlabel('Doğruluk (%)')
h=[Line2D([],[],ls='',marker=st[k][0],color=st[k][1],ms=7,label=k) for k in V]
fig.legend(handles=h,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(0.53,-0.07))
SAVE(fig,'Sekil_2_18.png',6.1)

# ---------- 2.22 ----------
P=np.loadtxt('_prof_222.csv',delimiter=','); im=np.array(Image.open('_dig_222.png').convert('RGB'))[0:430,0:430]
fig,ax=plt.subplots(1,2,figsize=(6.1,2.75),gridspec_kw={'width_ratios':[1,1.45],'wspace':0.28})
ax[0].imshow(im); ax[0].axis('off')
x,y=P[:,0],P[:,1]; inn=np.where(y>=250)[0]
ax[1].axvspan(x[inn].min(),x[inn].max(),color=LB,alpha=0.45,lw=0)
ax[1].plot(x,y,color=NV,lw=1.3); ax[1].axhline(250,color=OR,ls='--',lw=1.1); ax[1].text(0.2,290,'250 HU',color=ORD,fontsize=8.5)
ax[1].set_xlabel('A noktasından uzaklık (mm)'); ax[1].set_ylabel('BT değeri (HU)'); ax[1].set_xlim(0,16); ax[1].set_xticks(range(0,17,2)); ax[1].yaxis.set_major_formatter(virg)
panel_letter(ax[0],'a',dx=-0.02); panel_letter(ax[1],'b')
SAVE(fig,'Sekil_2_22.png',6.1)

# ---------- 2.23 ----------
J=json.load(open('_dig_223.json')); xt,yt=np.array(J['xt']),np.array(J['yt'])
px2x=lambda p: -50+(p-xt[0])*(40/(xt[-1]-xt[0])); px2y=lambda p: 15-(p-yt[0])*(35/(yt[-1]-yt[0]))
b=np.array(Image.open('_dig_223.png').convert('RGB')).astype(int); r,g,bb=b[...,0],b[...,1],b[...,2]
def poly(mask):
    mask=mask.copy(); mask[355:430,360:730]=False; mask[:,:140]=False; mask[766:,:]=False
    yy,xx=np.where(mask); cx,cy=xx.mean(),yy.mean(); th=np.arctan2(yy-cy,xx-cx); rr=np.hypot(xx-cx,yy-cy)
    bins=np.linspace(-np.pi,np.pi,121); out=[]
    for k in range(120):
        m=(th>=bins[k])&(th<bins[k+1])
        if m.sum(): t=(bins[k]+bins[k+1])/2; R_=np.median(rr[m]); out.append((cx+R_*np.cos(t),cy+R_*np.sin(t)))
    out=np.array(out); out=np.vstack([out,out[:1]]); return px2x(out[:,0]),px2y(out[:,1])
fig,ax=plt.subplots(figsize=(4.6,4.1))
xb,yb=poly((bb>r+40)&(bb>100)); xr,yr=poly((r>bb+70)&(r>150))
ax.plot(xb,yb,color=NV,lw=1.5,label='Sağ orbita kenarı'); ax.plot(xr,yr,color=OR,lw=1.5,label='Sol orbita kenarı (aynalanmış)')
labs={'mso':(-27,15.6),'fmo':(-48,6.9),'mf':(-10.3,4.0),'d':(-10.6,0.5),'ek':(-49.2,-9.7),'o':(-36,-19.4)}
for s in J['seg']:
    x1,y1,x2,y2=s
    if px2y((y1+y2)/2)>-6 and px2y((y1+y2)/2)<0 and px2x((x1+x2)/2)<-15 and px2x((x1+x2)/2)>-40: continue
    ax.plot([px2x(x1),px2x(x2)],[px2y(y1),px2y(y2)],color=GR,lw=0.9)
off={'mso':(0,10),'fmo':(-4,9),'mf':(10,4),'d':(10,-2),'ek':(-12,0),'o':(0,-12)}
for k,(lx,ly) in labs.items(): ax.annotate(k,(lx,ly),xytext=off[k],textcoords='offset points',ha='center',va='center',fontsize=9)
ax.set_xlabel('Orta sagital düzleme uzaklık (mm)'); ax.set_ylabel('Yükseklik (mm)'); ax.set_aspect('equal'); ax.margins(0.08)
ax.xaxis.set_major_formatter(virg); ax.yaxis.set_major_formatter(virg)
ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.16),ncol=1)
SAVE(fig,'Sekil_2_23.png',4.6)
print('tamam')
