import re, json, html, sys
sys.path.insert(0,'/home/claude/tamb'); from atif import *
E={int(k):v for k,v in json.load(open('/home/claude/tamb/esle.json')).items()}
F='h/word/document.xml'; x=open(F,encoding='utf-8').read()
k1=x.find('>KAYNAKLAR</w:t>'); k2=x.find('EK. YAZIM NOTLARI')
assert 0<k1<k2
def fmt(ns):
    ns=sorted(set(ns)); out=[]; i=0
    while i<len(ns):
        j=i
        while j+1<len(ns) and ns[j+1]==ns[j]+1: j+=1
        if j-i>=2: out.append(f'{ns[i]}–{ns[j]}')
        else: out+= [str(n) for n in ns[i:j+1]]
        i=j+1
    return '('+','.join(out)+')'
say=0; esz=[]
def isle_para(p):
    global say
    ts=list(re.finditer(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)',p))
    if not ts: return p
    parcalar=[html.unescape(m.group(2)) for m in ts]
    t=''.join(parcalar)
    yeni=[]
    for c in RX.finditer(t):
        n=atif_mi(t,c)
        if not n: continue
        if any(k not in E for k in n): esz.append((c.group(0),t[max(0,c.start()-30):c.start()])); continue
        r=fmt([E[k] for k in n])
        if r!=c.group(0): yeni.append((c.start(),c.end(),r))
    if not yeni: return p
    # karakter -> parca eslemesi
    sinir=[]; pos=0
    for s in parcalar: sinir.append((pos,pos+len(s))); pos+=len(s)
    parcalar=list(parcalar)
    for a,b,r in sorted(yeni,reverse=True):
        say+=1
        ia=next(i for i,(s,e) in enumerate(sinir) if s<=a<e)
        ib=next(i for i,(s,e) in enumerate(sinir) if s<b<=e)
        if ia==ib:
            s0=sinir[ia][0]; parcalar[ia]=parcalar[ia][:a-s0]+r+parcalar[ia][b-s0:]
        else:
            sa=sinir[ia][0]; sb=sinir[ib][0]
            parcalar[ia]=parcalar[ia][:a-sa]+r
            for i in range(ia+1,ib): parcalar[i]=''
            parcalar[ib]=parcalar[ib][b-sb:]
    out=[];last=0
    for m,s in zip(ts,parcalar):
        out.append(p[last:m.start()]); out.append(m.group(1)+html.escape(s,quote=False)+m.group(3)); last=m.end()
    out.append(p[last:]); return ''.join(out)
def bolge(seg):
    return re.sub(r'<w:p[ >].*?</w:p>', lambda m: isle_para(m.group(0)), seg, flags=re.S)
pre=x[:k1]; mid=x[k1:k2]; post=x[k2:]
x=bolge(pre)+mid+bolge(post)
open(F,'w',encoding='utf-8').write(x)
print('degisen atif',say,'eslesmeyen',len(esz)); print(esz[:20])
