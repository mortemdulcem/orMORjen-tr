import re, html, shutil, numpy as np
from PIL import Image
def sb_donustur(udir, sekiller):
    x=open(udir+'/word/document.xml',encoding='utf-8').read()
    rels=open(udir+'/word/_rels/document.xml.rels').read()
    rid={}
    for m in re.finditer(r'<Relationship [^>]*>',rels):
        a=re.search(r'Id="(rId\d+)"',m.group(0)); b=re.search(r'Target="([^"]+)"',m.group(0))
        if a and b: rid[a.group(1)]=b.group(1)
    yap=[]
    for m in re.finditer(r'<w:drawing>.*?</w:drawing>',x,re.S):
        txt=html.unescape(re.sub('<[^>]+>','',x[m.end():m.end()+4000]))
        c=re.search(r'Şekil (\d+\.\d+)\.',txt)
        if not c or c.group(1) not in sekiller: continue
        r=re.search(r'r:embed="(rId\d+)"',m.group(0)).group(1); tgt=udir+'/word/'+rid[r]
        shutil.copy(tgt, tgt+'.renkli_yedek') if not __import__('os').path.exists(tgt+'.renkli_yedek') else None
        im=Image.open(tgt+'.renkli_yedek').convert('RGB'); a=np.asarray(im).astype(float)
        v=a.min(axis=2)                       # doygun renkler koyulasir
        v=np.clip((v-40)/(228-40),0,1)*255     # dolgu beyaz, cizgi siyah
        Image.fromarray(v.astype(np.uint8),'L').save(tgt)
        yap.append((c.group(1),tgt.split('/')[-1]))
    print(yap)
