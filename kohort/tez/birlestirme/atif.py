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
    if re.search(r'\d+,\d+$',before): return None
    if re.search(r'(Erkek|kadın|parametreler|indeksleri)$',before): return None
    return n
def sirala(x, stop):
    order=[]
    for m in paras(x[:stop]):
        t=ptext(m.group(0))
        for c in RX.finditer(t):
            n=atif_mi(t,c)
            if n:
                for k in n:
                    if k not in order: order.append(k)
    return order
