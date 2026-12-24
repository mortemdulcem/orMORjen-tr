import re, html, os, shutil, subprocess, sys
TPL='/home/claude/tam/06_Sonuc.docx'
def yap(cikti, ogeler):
    """ogeler: [('h1',metin)|('h2',metin)|('p',metin)|('pb',metin bold)|('k',kaynak 10pt)|('m',madde)]"""
    d='/tmp/docyap_'+os.path.basename(cikti)[:-5]
    shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    subprocess.run(['unzip','-q','-o',TPL,'-d',d],check=True)
    X=d+'/word/document.xml'; x=open(X,encoding='utf-8').read()
    ps=re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S)
    H1,H2,P=ps[0],ps[1],ps[2]
    def doldur(t,s):
        return re.sub(r'<w:t(?: [^>]*)?>[^<]*</w:t>','<w:t xml:space="preserve">'+html.escape(s,quote=False)+'</w:t>',t,count=1)
    out=[]
    for k,s in ogeler:
        if k=='h1': out.append(doldur(H1,s))
        elif k=='h2': out.append(doldur(H2,s))
        elif k=='p': out.append(doldur(P,s))
        elif k=='pb': out.append(doldur(P.replace('<w:sz w:val="24"/>','<w:b/><w:bCs/><w:sz w:val="24"/>',1),s))
        elif k=='k': out.append(doldur(P.replace('<w:sz w:val="24"/>','<w:sz w:val="20"/>',1),s))
        elif k=='m': out.append(doldur(P.replace('<w:ind w:firstLine="709"/>','<w:ind w:left="709" w:hanging="357"/>'),'• '+s))
    b=x.index(ps[0]); e=x.index('<w:sectPr')
    x=x[:b]+''.join(out)+x[e:]; open(X,'w',encoding='utf-8').write(x)
    if os.path.exists(cikti): os.remove(cikti)
    subprocess.run(f'cd {d} && zip -qXrD "{cikti}" .',shell=True,check=True)
