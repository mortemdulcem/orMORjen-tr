import re, sys, shutil, html
from PIL import Image
def uygula(udir, plan):
    D=udir+'/word/document.xml'; x=open(D,encoding='utf-8').read()
    rels=open(udir+'/word/_rels/document.xml.rels').read()
    rid={m.group(1):m.group(2) for m in re.finditer(r'<Relationship [^>]*?Id="(rId\d+)"[^>]*?Target="([^"]+)"',rels)}
    rid.update({m.group(2):m.group(1) for m in re.finditer(r'<Relationship [^>]*?Target="([^"]+)"[^>]*?Id="(rId\d+)"',rels)})
    out=[];last=0;yap=set()
    for m in re.finditer(r'<w:drawing>.*?</w:drawing>',x,re.S):
        txt=html.unescape(re.sub('<[^>]+>','',x[m.end():m.end()+4000]))
        c=re.search(r'Şekil (\d+\.\d+)\.',txt)
        if not c or c.group(1) not in plan: continue
        k=c.group(1); yeni,wcm=plan[k]; d=m.group(0)
        r=re.search(r'r:embed="(rId\d+)"',d).group(1); tgt=udir+'/word/'+rid[r]
        if yeni: shutil.copy(yeni,tgt)
        im=Image.open(tgt); cx=int(wcm*360000); cy=int(cx*im.height/im.width)
        d2=re.sub(r'<wp:extent cx="\d+" cy="\d+"',f'<wp:extent cx="{cx}" cy="{cy}"',d)
        d2=re.sub(r'<a:ext cx="\d+" cy="\d+"',f'<a:ext cx="{cx}" cy="{cy}"',d2)
        out.append(x[last:m.start()]); out.append(d2); last=m.end(); yap.add(k)
    out.append(x[last:]); open(D,'w',encoding='utf-8').write(''.join(out))
    print('degisen',sorted(yap,key=lambda s:float(s)),'eksik',set(plan)-yap)
