
import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from statsmodels.stats.proportion import proportion_confint
from matplotlib.lines import Line2D
apply_figure_style(font='Liberation Serif', sizes=(10,9,8))
NV,OR='#1F4E79','#E07B39'
A1=pd.read_csv('tez_0CR_A1_esik.csv'); A1=A1[pd.to_numeric(A1.esik,errors='coerce').notna()].copy(); A1['esik']=A1.esik.astype(float)
B='/home/claude/ormorjen-tr/kohort/tez/'
yl,pL=np.load('.cal_pL.npy').T; lr=np.load(B+'loo_olasilik_LR.npy'); yr,pR=lr[:,0],lr[:,1]
fig,ax=plt.subplots(1,3,figsize=(6.1,2.35),layout='constrained')
for m,c,mk in [('LDA',NV,'^'),('LR',OR,'o')]:
    d=A1[A1.model==m]
    ax[0].plot(d.esik,d.dogruluk,color=c,marker=mk,ms=3.5,lw=1.2,mfc=c if m=='LDA' else 'white')
    ax[0].plot(d.esik,d.siniflanan,color=c,marker=mk,ms=3.5,lw=1.0,ls='--',mfc=c if m=='LDA' else 'white')
ax[0].set_xlabel('Sonsal olasılık eşiği'); ax[0].set_ylabel('Yüzde'); ax[0].set_ylim(0,106)
ax[0].set_xticks([.5,.6,.7,.8,.95]); ax[0].set_xticklabels(['0,50','0,60','0,70','0,80','0,95'])
ax[0].text(.76,99,'doğruluk',fontsize=8,color='#444'); ax[0].text(.515,40,'sınıflanan',fontsize=8,color='#444')
ax[1].plot([0,1],[0,1],color='#BDD7EE',lw=1,zorder=0)
for (yy,pp),c,mk,fc in [((yl,pL),NV,'^',NV),((yr,pR),OR,'o','white')]:
    q=pd.qcut(pp,10,labels=False); g=pd.DataFrame({'q':q,'p':pp,'y':yy}).groupby('q').agg(p=('p','mean'),k=('y','sum'),n=('y','size'))
    lo,hi=proportion_confint(g.k,g.n,method='wilson'); ob=g.k/g.n
    ax[1].errorbar(g.p,ob,yerr=[ob-lo,hi-ob],fmt=mk,color=c,mfc=fc,ms=3.5,lw=0.8,capsize=1.5)
ax[1].set_xlabel('Ortalama tahmin edilen olasılık'); ax[1].set_ylabel('Gözlenen erkek oranı'); ax[1].set_xlim(-.03,1.03); ax[1].set_ylim(-.03,1.03)
l10=np.log10(np.clip(pL,1e-9,1-1e-9)/(1-np.clip(pL,1e-9,1-1e-9))); xs=np.linspace(-3,3,301)
ax[2].plot(xs,[(l10[yl==1]>=x).mean() for x in xs],color=NV,lw=1.4)
ax[2].plot(xs,[(l10[yl==0]>=x).mean() for x in xs],color=OR,lw=1.4,ls='--')
ax[2].axvline(0,color='#BDD7EE',lw=1,zorder=0)
ax[2].set_xlabel('log$_{10}$ olabilirlik oranı (x)'); ax[2].set_ylabel('log$_{10}$ OO ≥ x olan oran'); ax[2].set_xlim(-3,3); ax[2].set_ylim(-.02,1.02)
for a,l in zip(ax,'abc'): panel_letter(a,l,case='upper')
h=[Line2D([],[],color=NV,marker='^',ms=4,lw=1.2,label='Diskriminant fonksiyonu'),Line2D([],[],color=OR,marker='o',mfc='white',ms=4,lw=1.2,label='Lojistik regresyon'),
   Line2D([],[],color='#666',lw=1.2,label='Doğruluk (A) / erkek (C)'),Line2D([],[],color='#666',lw=1.0,ls='--',label='Sınıflanan (A) / kadın (C)')]
fig.legend(handles=h,loc='outside lower center',ncols=4,fontsize=8)
# Shows: Adli raporlama: (A) eşik–doğruluk/sınıflanan çizgi; (B) on dilimde kalibrasyon noktaları ve %95 GA; (C) Tippett eğrisi, erkek ve kadın. Eşik 0,95'te LDA doğruluğu %96,94, sınıflanan %24,94.
# Changed: 0,90 eşik etiketi kaldırıldı; "doğruluk" ve "sınıflanan" yazıları çizgilerden uzağa taşındı.
# Methods:
# 1. 393 bireyde 6 değişkenli diskriminant fonksiyonu ve 7 değişkenli lojistik regresyon için birini dışarıda bırak (LOO) olasılıkları kullanıldı.
# 2. (A) max(p, 1−p) ≥ eşik olan bireyler sınıflandı; her eşikte doğruluk ve sınıflanan yüzde çizildi.
# 3. (B) Olasılıklar eşit sayılı on dilime ayrıldı; gözlenen erkek oranı Wilson %95 güven aralığıyla verildi; köşegen kusursuz kalibrasyon.
# 4. (C) Eşit önselde olabilirlik oranı p/(1−p); diskriminant fonksiyonu için her eşik x'te log10 OO ≥ x olan erkek ve kadın oranı (Tippett).
fig.savefig('sekil_adli_raporlama.png',dpi=800)
check_figure(fig,'sekil_adli_raporlama.png',final_width_in=6.1,min_pt=8)
plt.close(fig)
