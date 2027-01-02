import subprocess, re, json
N=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','pdf/Tez_Tam_duz.pdf'],capture_output=True,text=True).stdout).group(1))
txt=subprocess.run(['pdftotext','-layout','pdf/Tez_Tam_duz.pdf','-'],capture_output=True,text=True).stdout
pages=txt.split('\f')[:N]
norm=lambda s: re.sub(r'\s+','',s).upper().replace('İ','I').replace('I','I')
NP=[norm(p) for p in pages]
def bul(key,start,satirbasi=False):
    if satirbasi:
        rx=re.compile(r'^\s*'+re.escape(key)+r'\s',re.M)
        for k in range(start,N):
            if rx.search(pages[k]): return k
        return None
    kk=norm(key)[:40]
    for k in range(start,N):
        if kk in NP[k]: return k
    return None
etik=bul('ETİK BEYAN VE İNTİHAL',0); gir=None
L=json.load(open('liste.json'))
# giris: '1. GİRİŞ VE AMAÇ' baslik sayfasi (icindekiler sonrasi)
sek=bul('ŞEKİL LİSTESİ',etik+1)
k=sek+1
while True:
    k=bul('1. GİRİŞ VE AMAÇ',k)
    if re.search(r'^\s*1\. GİRİŞ VE AMAÇ\s*$',pages[k],re.M) and 'ÖZET' not in pages[k][:0]: 
        # icindekiler sayfalari noktali satir icerir; basligin noktasiz olmasi gerekir
        if not re.search(r'1\. GİRİŞ VE AMAÇ\s*\.{3,}',pages[k]): gir=k; break
    k+=1
def roman(n):
    v=[(10,'x'),(9,'ix'),(5,'v'),(4,'iv'),(1,'i')]; s=''
    for a,b in v:
        while n>=a: s+=b; n-=a
    return s
def goster(k): return roman(k-etik+1) if k<gir else str(k-gir+1)
res={'toc':[],'kap':[]}
cur=etik+1
for d,t in L['toc']:
    if t in ('TEŞEKKÜR','KISALTMALAR','TABLO LİSTESİ','ŞEKİL LİSTESİ'):
        k=None; s=cur
        while True:
            k=bul(t,s)
            if k is None: break
            if not re.search(re.escape(t)+r'\s*\.{3,}',pages[k]): break
            s=k+1
    else:
        k=bul(t,max(cur,gir) if not t in('ÖZET','ABSTRACT') else cur)
        # icindekiler sayfalarindaki noktali satirlari atla
        while k is not None and k<gir and t not in('ÖZET','ABSTRACT'): k=bul(t,k+1)
        while k is not None and t in('ÖZET','ABSTRACT') and re.search(re.escape(t)+r'\s*\.{3,}',pages[k]): k=bul(t,k+1)
    if k is None: print('BULUNAMADI',t); res['toc'].append('?'); continue
    cur=k; res['toc'].append(goster(k))
cur=gir
for typ,t in L['kap']:
    lab=re.match(r'^((?:Tablo|Şekil) \d+\.\d+\.)',t).group(1)
    k=bul(lab,cur,satirbasi=True)
    if k is None: print('BULUNAMADI',lab); res['kap'].append('?'); continue
    cur=k; res['kap'].append(goster(k))
json.dump(res,open('sayfa.json','w'))
print('etik',etik,'giris',gir,'toplam',N); print(res['toc'][:12], res['toc'][-5:]); print(res['kap'][:8], res['kap'][-4:])
