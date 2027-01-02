import re, html, sys
sys.path.insert(0,'/home/claude/tamb'); from atif import atiflar
F='/home/claude/duz/h/word/document.xml'; x=open(F,encoding='utf-8').read()
TX=re.compile(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)')
def ptext(p): return html.unescape(''.join(m.group(2) for m in TX.finditer(p)))
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
T=[ptext(m.group(0)) for m in P]
kh=T.index('KAYNAKLAR'); oz=T.index('ÖZGEÇMİŞ')
S=[]
for t in T[:kh]:
    for a,b,n,_ in atiflar(t):
        for k in n:
            if k not in S: S.append(k)
ref={}; refidx=[]
for i in range(kh+1,oz):
    m=re.match(r'(\d+)\. (.*)$',T[i],flags=re.S)
    if m: ref[int(m.group(1))]=m.group(2); refidx.append(i)
print('atif edilen',len(S),'kaynak',len(ref))
print('kaynakta yok:',sorted(set(S)-set(ref)),' atifsiz kaynak:',sorted(set(ref)-set(S)))
assert set(S)==set(ref) and len(refidx)==len(S)
E={o:i+1 for i,o in enumerate(S)}
def fmt(ns):
    ns=sorted(set(ns)); out=[]; i=0
    while i<len(ns):
        j=i
        while j+1<len(ns) and ns[j+1]==ns[j]+1: j+=1
        if j-i>=2: out.append(f'{ns[i]}–{ns[j]}')
        else: out+=[str(n) for n in ns[i:j+1]]
        i=j+1
    return '('+','.join(out)+')'
def setsegs(p,segs):
    ts=list(TX.finditer(p)); out=[]; last=0
    for m,s in zip(ts,segs):
        op=m.group(1)
        if 'xml:space' not in op: op=op.replace('<w:t','<w:t xml:space="preserve"',1)
        out.append(p[last:m.start()]); out.append(op+html.escape(s,quote=False)+m.group(3)); last=m.end()
    out.append(p[last:]); return ''.join(out)
say=0
def isle(p):
    global say
    ts=list(TX.finditer(p))
    if not ts: return p
    segs=[html.unescape(m.group(2)) for m in ts]; t=''.join(segs)
    ys=[]
    for a,b,n,tur in atiflar(t):
        r=fmt([E[k] for k in n]) if tur=='p' else str(E[n[0]])
        if r!=t[a:b]: ys.append((a,b,r))
    if not ys: return p
    bd=[];pos=0
    for s in segs: bd.append((pos,pos+len(s))); pos+=len(s)
    for a,b,r in sorted(ys,reverse=True):
        say+=1
        ia=next(i for i,(s,e) in enumerate(bd) if s<=a<e); ib=next(i for i,(s,e) in enumerate(bd) if s<b<=e)
        if ia==ib: s0=bd[ia][0]; segs[ia]=segs[ia][:a-s0]+r+segs[ia][b-s0:]
        else:
            sa=bd[ia][0]; sb=bd[ib][0]; segs[ia]=segs[ia][:a-sa]+r
            for i in range(ia+1,ib): segs[i]=''
            segs[ib]=segs[ib][b-sb:]
    return setsegs(p,segs)
refset=set(refidx); out=[]; last=0; k=0
for i,m in enumerate(P):
    out.append(x[last:m.start()]); last=m.end(); p=m.group(0)
    if i in refset:
        k+=1; ts=list(TX.finditer(p)); segs=['']*len(ts); segs[0]=f'{k}. {ref[S[k-1]]}'; p=setsegs(p,segs)
    elif i<kh or i>oz: p=isle(p)
    out.append(p)
out.append(x[last:]); x=''.join(out); open(F,'w',encoding='utf-8').write(x)
print('degisen atif',say)
# denetim
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S)); T=[ptext(m.group(0)) for m in P]; kh=T.index('KAYNAKLAR')
S2=[]
for t in T[:kh]:
    for a,b,n,_ in atiflar(t):
        for kk in n:
            if kk not in S2: S2.append(kk)
print('ilk gecis sirasi dogru:',S2==list(range(1,len(S2)+1)), len(S2))
