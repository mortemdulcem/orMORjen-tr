import re, sys, collections
T=open('/tmp/rnd/t.txt',encoding='utf-8').read(); pages=T.split('\f')
# --- sayi eki denetimi
BIR=['sıfır','bir','iki','üç','dört','beş','altı','yedi','sekiz','dokuz']
ON=['','on','yirmi','otuz','kırk','elli','altmış','yetmiş','seksen','doksan']
def son_kelime(s):
    s=s.replace('.','')
    n=int(s) if s else 0
    if n==0: return 'sıfır'
    if n%1000000==0 and n>0: return 'milyon'
    if n%1000==0: return 'bin'
    if n%100==0: return 'yüz'
    if n%10==0: return ON[(n%100)//10]
    return BIR[n%10]
def okunus(num):
    num=num.replace('−','').replace('-','')
    if ',' in num:
        dec=num.split(',')[1]
        return son_kelime(dec.lstrip('0') or '0') if dec.strip('0') else 'sıfır'
    return son_kelime(num)
SERT='çfhkpsşt'
def unluler(w): return [c for c in w if c in 'aeıioöuü']
def beklenen(w,ek):
    v=unluler(w)[-1]; on=v in 'eiöü'; yuv=v in 'oöuü'
    serte=w[-1] in SERT
    e0=ek[0]; err=[]
    if e0 in 'dt':
        if serte and e0=='d': err.append('t olmalı')
        if not serte and e0=='t': err.append('d olmalı')
    eu=[c for c in ek if c in 'aeıioöuü']
    if eu:
        x=eu[0]
        if x in 'ae':
            exp='e' if on else 'a'
        else:
            exp=('ü' if yuv else 'i') if on else ('u' if yuv else 'ı')
        if x!=exp: err.append(f'ünlü {exp} olmalı')
    # unlu ile biten sayi + iyelik: 'si/sı' gerekir
    if w[-1] in 'aeıioöuü' and ek[0] in 'ıiuü': err.append('kaynaştırma (s/y) eksik')
    if w[-1] not in 'aeıioöuü' and ek[0] in 'sy' and len(ek)>1 and ek[1] in 'aeıioöuü' and not ek.startswith(('yle','yla')): err.append('gereksiz kaynaştırma')
    return err
RX=re.compile(r"(%?)(\d[\d.]*(?:,\d+)?)[’'](\w+)")
bul=[]
for pi,p in enumerate(pages,1):
    for m in RX.finditer(p):
        num,ek=m.group(2),m.group(3)
        if ek.startswith(('lik','lık','luk','lük')): 
            w=okunus(num); e=beklenen(w,ek)
        else:
            w=okunus(num); e=beklenen(w,ek)
        if e: bul.append((pi,m.group(0),w,'; '.join(e)))
print('SAYI EKI HATALARI',len(bul))
for b in bul: print(' s.%d  %s  (%s) -> %s'%b)
