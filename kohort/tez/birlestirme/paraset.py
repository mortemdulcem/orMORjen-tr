import re,html
def para_edit(x, start, fn):
    """start ile baslayan paragrafin metnini fn(metin) ile degistirir; ilk w:t'ye yazar, digerlerini bosaltir"""
    out=[];n=0
    def rep(m):
        nonlocal n
        p=m.group(0)
        ts=re.findall(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)',p)
        t=html.unescape(''.join(a[1] for a in ts))
        if not t.startswith(start): return p
        new=fn(t)
        if new==t: return p
        n+=1; k=[0]
        def rt(mm):
            k[0]+=1
            if k[0]==1: return '<w:t xml:space="preserve">'+html.escape(new,quote=False)+'</w:t>'
            return '<w:t xml:space="preserve"></w:t>'
        return re.sub(r'<w:t(?: [^>]*)?>[^<]*</w:t>',rt,p)
    x=re.sub(r'<w:p[ >].*?</w:p>',rep,x,flags=re.S)
    return x,n
