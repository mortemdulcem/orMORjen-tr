"""Tablo ve sekil altyazilarini tek bicime getirir (birlesik h/word/document.xml)."""
import re, copy
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def el(tag,**a):
    e=etree.Element(W+tag)
    for k,v in a.items(): e.set(W+k,v)
    return e
F='/home/claude/tamb/h/word/document.xml'
tr=etree.parse(F); root=tr.getroot(); body=root.find(W+'body')
tx=lambda e:''.join(e.itertext())
# ---- tablolar
nt=0
for tbl in body.iter(W+'tbl'):
    nt+=1
    tp=tbl.find(W+'tblPr')
    old=tp.find(W+'tblBorders')
    if old is not None: tp.remove(old)
    b=el('tblBorders')
    for side,val,sz,col in [('top','single','8','000000'),('left','nil','0','auto'),('bottom','single','8','000000'),('right','nil','0','auto'),('insideH','single','2','BFBFBF'),('insideV','nil','0','auto')]:
        b.append(el(side,val=val,sz=sz,space='0',color=col))
    # sema sirasi: tblStyle,tblpPr,tblOverlap,bidiVisual,tblStyleRowBandSize,tblStyleColBandSize,tblW,jc,tblCellSpacing,tblInd,tblBorders
    sonra=[c for c in tp if etree.QName(c).localname in ('shd','tblLayout','tblCellMar','tblLook','tblCaption','tblDescription')]
    if sonra: sonra[0].addprevious(b)
    else: tp.append(b)
    rows=tbl.findall(W+'tr')
    for ri,tr_ in enumerate(rows):
        trPr=tr_.find(W+'trPr')
        if trPr is None:
            trPr=el('trPr'); tr_.insert(0 if tr_[0].tag!=W+'tblPrEx' else 1,trPr)
        if trPr.find(W+'cantSplit') is None: trPr.insert(0,el('cantSplit'))
        if ri==0 and trPr.find(W+'tblHeader') is None: trPr.append(el('tblHeader'))
        for tc in tr_.findall(W+'tc'):
            tcPr=tc.find(W+'tcPr')
            if tcPr is not None:
                for t in ('tcBorders','shd'):
                    for x in tcPr.findall(W+t): tcPr.remove(x)
                if ri==0:
                    tb=el('tcBorders'); tb.append(el('bottom',val='single',sz='6',space='0',color='000000'))
                    # tcBorders tcW,gridSpan,vMerge sonrasinda
                    k=[c for c in tcPr if etree.QName(c).localname in ('shd','noWrap','tcMar','textDirection','tcFitText','vAlign','hideMark')]
                    if k: k[0].addprevious(tb)
                    else: tcPr.append(tb)
            for r in tc.iter(W+'r'):
                rPr=r.find(W+'rPr')
                if rPr is None: rPr=el('rPr'); r.insert(0,rPr)
                for t in ('sz','szCs'):
                    e=rPr.find(W+t)
                    if e is None:
                        e=el(t); rPr.append(e)
                    e.set(W+'val','18')
                if ri==0 and rPr.find(W+'b') is None:
                    rPr.insert(1 if rPr.find(W+'rFonts') is not None else 0, el('b'))
            for p in tc.iter(W+'p'):
                pPr=p.find(W+'pPr')
                if pPr is not None:
                    for x in pPr.findall(W+'shd'): pPr.remove(x)
# rPr ogelerini sema sirasina diz
SIRA=['rStyle','rFonts','b','bCs','i','iCs','caps','smallCaps','strike','dstrike','outline','shadow','emboss','imprint','noProof','snapToGrid','vanish','webHidden','color','spacing','w','kern','position','sz','szCs','highlight','u','effect','bdr','shd','fitText','vertAlign','rtl','cs','em','lang','eastAsianLayout','specVanish','oMath']
def diz(rPr):
    ch=list(rPr); ch.sort(key=lambda c: SIRA.index(etree.QName(c).localname) if etree.QName(c).localname in SIRA else 99)
    for c in ch: rPr.append(c)
for rPr in body.iter(W+'rPr'): diz(rPr)
# ---- altyazilar
na=0
for p in body.iter(W+'p'):
    t=tx(p); m=re.match(r'(Şekil|Tablo) \d+\.\d+\.',t)
    if not m or len(t)>1500: continue
    if p.getparent().tag!=W+'body': continue
    na+=1; tur=m.group(1); etiket=m.group(0)
    pPr=p.find(W+'pPr')
    if pPr is None: pPr=el('pPr'); p.insert(0,pPr)
    for c in list(pPr):
        if etree.QName(c).localname in ('spacing','jc','keepNext','keepLines','ind'): pPr.remove(c)
    yeni=[]
    if tur=='Tablo': yeni=[el('keepNext'),el('keepLines'),el('spacing',after='80',before='240',line='240',lineRule='auto'),el('jc',val='both')]
    else: yeni=[el('keepLines'),el('spacing',after='240',before='80',line='240',lineRule='auto'),el('jc',val='both')]
    # pPr sirasi: pStyle,keepNext,keepLines,...,spacing,ind,...,jc
    ps=pPr.find(W+'pStyle'); i0=1 if ps is not None else 0
    for k,e in enumerate(yeni[:-2] if tur=='Tablo' else yeni[:-2]): pPr.insert(i0+k,e)
    rpr_=pPr.find(W+'rPr'); sp,jc=yeni[-2],yeni[-1]
    if rpr_ is not None: rpr_.addprevious(sp); rpr_.addprevious(jc)
    else: pPr.append(sp); pPr.append(jc)
    runs=[r for r in p.iter(W+'r') if r.find(W+'t') is not None]
    for r in runs:
        rPr=r.find(W+'rPr')
        if rPr is None: rPr=el('rPr'); r.insert(0,rPr)
        for x in rPr.findall(W+'b')+rPr.findall(W+'bCs'): rPr.remove(x)
        for tg in ('sz','szCs'):
            e=rPr.find(W+tg)
            if e is None: e=el(tg); rPr.append(e)
            e.set(W+'val','22')
        diz(rPr)
    # etiketi kalin yap: ilk run(lar) bolunur
    kalan=len(etiket)
    for r in runs:
        if kalan<=0: break
        te=r.find(W+'t'); s=te.text or ''
        if len(s)<=kalan:
            r.find(W+'rPr').insert(1,el('b')); diz(r.find(W+'rPr')); kalan-=len(s)
        else:
            r2=copy.deepcopy(r); te.text=s[:kalan]; te.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
            r2.find(W+'t').text=s[kalan:]; r2.find(W+'t').set('{http://www.w3.org/XML/1998/namespace}space','preserve')
            r.addnext(r2); r.find(W+'rPr').insert(1,el('b')); diz(r.find(W+'rPr')); kalan=0
tr.write(F,xml_declaration=True,encoding='UTF-8',standalone=True)
print('tablo',nt,'altyazi',na)
