import re, sys, html
RX=re.compile(r'\((\d{1,3}(?:\s*[-–]\s*\d{1,3})?(?:\s*,\s*\d{1,3}(?:\s*[-–]\s*\d{1,3})?)*)\)')
def nums(g):
    out=[]
    for part in re.split(r'\s*,\s*',g):
        m=re.match(r'(\d+)\s*[-–]\s*(\d+)$',part)
        if m:
            a,b=int(m.group(1)),int(m.group(2))
            if b<a: return None
            out+=list(range(a,b+1))
        else: out.append(int(part))
    return out
def paras(x): return list(re.finditer(r'<w:p[ >].*?</w:p>', x, flags=re.S))
def ptext(p): return html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)</w:t>', p)))
def atif_mi(t,c):
    n=nums(c.group(1))
    if not n or max(n)>221 or min(n)<1: return None
    before=t[:c.start()].rstrip()
    if before.endswith((':',';')) and re.match(r'\s+\w',t[c.end():]): return None
    if re.search(r'\d+,\d+$',before) and re.search(r'[,–-]',c.group(1)): return None
    if any(b<=a for a,b in zip(n,n[1:])): return None
    if re.search(r'(Erkek|kadın|parametreler|indeksleri)$',before): return None
    return n
RXN=re.compile(r'(?<!\d)(\d{1,3})(?= numaralı kaynak)')
def atiflar(t):
    out=[]
    for c in RX.finditer(t):
        n=atif_mi(t,c)
        if n: out.append((c.start(),c.end(),n,'p'))
    for c in RXN.finditer(t):
        k=int(c.group(1))
        if 1<=k<=221: out.append((c.start(),c.end(),[k],'n'))
    return sorted(out)
def sirala(x, stop):
    order=[]
    for m in paras(x[:stop]):
        t=ptext(m.group(0))
        for a,b,n,_ in atiflar(t):
                for k in n:
                    if k not in order: order.append(k)
    return order
