import os, warnings; warnings.filterwarnings('ignore')
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError): apply_figure_style = set_frame = panel_letter = check_figure = lambda *a, **k: {}
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
DPI=800; W_IN=6.1; NV='#1F4E79'; BL='#2E75B6'; OR='#E07B39'; ORA='#F8CBAD'; ORD='#C55A11'
virg=FuncFormatter(lambda v,p:(f'{v:g}').replace('.',',').replace('-','−'))
def SAVE(fig,ad,w,bb='tight'): fig.savefig(ad,dpi=DPI,bbox_inches=bb); check_figure(fig,ad,final_width_in=w,min_pt=8,bbox_inches=bb); plt.close(fig)
apply_figure_style(sizes=(10,9,8)); plt.rcParams['font.family']='Liberation Serif'; plt.rcParams['mathtext.fontset']='dejavuserif'
B='../ormorjen-tr/kohort/tez/'; PR=pd.read_csv(B+'tez_populasyon_karsilastirma.csv')
kisa_olc={'Orbita genişliği (mf–ek)':'Genişlik (mf–ek)','Orbita yüksekliği':'Yükseklik','Apertür çevresi':'Apertür çevresi','İnterorbital mesafe (mf–mf)':'İnterorbital (mf–mf)','Biorbital genişlik (ek–ek)':'Biorbital (ek–ek)','Orbita hacmi':'Hacim','Apertür alanı':'Apertür alanı','Orbita genişliği (d–ek), sol':'Genişlik (d–ek), sol','Orbita genişliği (d–ek), sağ':'Genişlik (d–ek), sağ','Orbita yüksekliği, sol':'Yükseklik, sol','Orbita yüksekliği, sağ':'Yükseklik, sağ','Orbital indeks (d–ek), sol':'İndeks (d–ek), sol','Orbital indeks (d–ek), sağ':'İndeks (d–ek), sağ'}
kisa_ulke={'Türkiye (Adana)':'Türkiye','Çin':'Çin','Gana':'Gana','Güney Afrika (Siyah)':'G. Afrika, Sahra altı kökenli','Güney Afrika (Beyaz)':'G. Afrika, Avrupa kökenli'}
P2=PR[PR.uyum!='uyumsuz'].copy(); P2['se']=np.sqrt((P2.tr_n+P2.lit_n)/(P2.tr_n*P2.lit_n)+P2.g**2/(2*(P2.tr_n+P2.lit_n)))
assert P2.ulke.isin(kisa_ulke).all()
P2['etiket']=P2.ulke.map(kisa_ulke)+' — '+P2.olcum.map(kisa_olc)+np.where(P2.uyum=='kısmen',' †','')
et=list(dict.fromkeys(P2.etiket)); yy={e:i for i,e in enumerate(et[::-1])}
fig,a=plt.subplots(figsize=(W_IN,0.21*len(et)+0.9)); fig.subplots_adjust(left=0.43,right=0.98,top=0.99,bottom=0.09)
for i in range(len(et)):
    if i%2==0: a.axhspan(i-0.5,i+0.5,color='#F2F7FC',zorder=0,lw=0)
for c,off,mc,fc in (('E',0.17,NV,BL),('K',-0.17,ORD,ORA)):
    s=P2[P2.cinsiyet==c]; y_=np.array([yy[e] for e in s.etiket])+off
    a.errorbar(s.g,y_,xerr=1.96*s.se,fmt='o',ms=3.8,mfc=fc,mec=mc,color=mc,lw=0.9,capsize=0,label='Erkek' if c=='E' else 'Kadın')
a.axvline(0,color='0.45',lw=0.7); a.set_yticks(range(len(et))); a.set_yticklabels(et[::-1]); a.set_xlabel('Hedges g (Türk − kaynak), %95 GA'); a.xaxis.set_major_formatter(virg)
a.legend(loc='lower right',frameon=False); a.set_ylim(-0.7,len(et)-0.3)
print(len(P2),(P2.q<0.05).sum())
# Shows: Populasyon karsilastirmasi: tanimi uyumlu 25 olcum, Turk orneklemi ile kaynak arasi Hedges g ve %95 GA, erkek ve kadin ayri; 52 karsilastirmanin 41'i BH q<0,05.
# Changed: Guney Afrika gruplari kaynaktaki 'Black/White' yerine cografi koken adlariyla (Sahra alti kokenli / Avrupa kokenli) etiketlendi; sol bosluk genisletildi.
# Methods: sekil_populasyon_orman.png
# 1. Yayimlanmis BT/KIBT calismalarinin cinsiyete gore ortalama, SS ve n degerleri (on kayit 0CN secim kurali).
# 2. Turk degeri ayni tanimla bu calismanin 393 bireyinden (d-ek genisligi landmarklardan hesaplandi).
# 3. Welch t ve Hedges g ozet istatistiklerden; tanimi uyumsuz olcumler cizilmedi; † kismen uyumlu tanim.
SAVE(fig,'sekil_populasyon_orman.png',W_IN,bb=None)