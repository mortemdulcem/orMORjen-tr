import re, html, sys, json
sys.path.insert(0,'/home/claude/tamb'); from atif import atiflar
exec(open('/home/claude/duz/duzeltmeler.py',encoding='utf-8').read())
F='/home/claude/duz/h/word/document.xml'
x=open(F,encoding='utf-8').read()
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
TX=re.compile(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)')
def ptext(p): return html.unescape(''.join(m.group(2) for m in TX.finditer(p)))
def setsegs(p,segs):
    ts=list(TX.finditer(p)); out=[]; last=0
    for m,s in zip(ts,segs):
        op=m.group(1)
        if 'xml:space' not in op: op=op.replace('<w:t','<w:t xml:space="preserve"',1)
        out.append(p[last:m.start()]); out.append(op+html.escape(s,quote=False)+m.group(3)); last=m.end()
    out.append(p[last:]); return ''.join(out)
def edit(p,old,new):
    ts=list(TX.finditer(p)); segs=[html.unescape(m.group(2)) for m in ts]; t=''.join(segs)
    c=t.count(old)
    if c!=1: raise SystemExit(f'BULUNAMADI/COKLU ({c}): {old[:80]}')
    a=t.index(old); b=a+len(old)
    bd=[];pos=0
    for s in segs: bd.append((pos,pos+len(s))); pos+=len(s)
    ia=next(i for i,(s,e) in enumerate(bd) if s<=a<e)
    ib=next(i for i,(s,e) in enumerate(bd) if s<b<=e)
    if ia==ib:
        s0=bd[ia][0]; segs[ia]=segs[ia][:a-s0]+new+segs[ia][b-s0:]
    else:
        sa=bd[ia][0]; sb=bd[ib][0]
        segs[ia]=segs[ia][:a-sa]+new
        for i in range(ia+1,ib): segs[i]=''
        segs[ib]=segs[ib][b-sb:]
    return setsegs(p,segs)
def settext(p,text):
    ts=list(TX.finditer(p)); segs=['']*len(ts); segs[0]=text
    p=setsegs(p,segs)
    return re.sub(r' w14:(paraId|textId)="[^"]*"','',p)
yeni={}
for i,a,b in R:
    p=yeni.get(i,P[i].group(0)); yeni[i]=edit(p,a,b)
ekle={}
for i,t in INS: ekle.setdefault(i,[]).append(settext(yeni.get(i,P[i].group(0)),t))
# kaynak 45 paragrafini bul
sil=set(SIL_PARA)
assert ptext(P[4800].group(0)).startswith('EK. AÇIK KALAN'), ptext(P[4800].group(0))
out=[];last=0
for i,m in enumerate(P):
    out.append(x[last:m.start()]); last=m.end()
    if i in sil: continue
    out.append(yeni.get(i,m.group(0)))
    for e in ekle.get(i,[]): out.append(e)
out.append(x[last:]); x=''.join(out)
# yeni kaynaklari son kaynak girdisinin arkasina ekle
P=list(re.finditer(r'<w:p[ >].*?</w:p>',x,flags=re.S))
son=[m for m in P if re.match(r'210\. ',ptext(m.group(0)))]; assert len(son)==1; son=son[0]
kl=''.join(settext(son.group(0),f'{k}. {v}') for k,v in sorted(YENI_KAYNAK.items()))
x=x[:son.end()]+kl+x[son.end():]
open(F,'w',encoding='utf-8').write(x)
print('duzeltme',len(R),'ekleme',len(INS),'silinen',len(sil),'yeni kaynak',len(YENI_KAYNAK))
