"""Sekillerin sigmayip sayfa altinda bos alan biraktigi yerleri duzeltir.
Birlesik h/word/document.xml uzerinde calisir; LibreOffice cizimine gore yineleme yapar."""
import re, subprocess, os, sys
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
WP='{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
B='/home/claude/tamb/'; SOFF=sys.argv[1]
def ciz():
    if os.path.exists(B+'duz.docx'): os.remove(B+'duz.docx')
    subprocess.run(f'cd {B}h && zip -qXrD {B}duz.docx .',shell=True,check=True)
    os.makedirs('/tmp/duz',exist_ok=True)
    import glob
    for f in glob.glob('/tmp/duz/*.pdf')+glob.glob('/tmp/duz/.~lock*')+glob.glob('/tmp/duz/lu*.tmp'): os.remove(f)
    subprocess.run(['timeout','600','python3',SOFF,'--headless','--convert-to','pdf','--outdir','/tmp/duz',B+'duz.docx'],capture_output=True)
    assert os.path.exists('/tmp/duz/duz.pdf'), 'PDF uretilemedi'
    subprocess.run(['pdftotext','-bbox-layout','/tmp/duz/duz.pdf','/tmp/duz/bb.html'],check=True)
    h=open('/tmp/duz/bb.html',encoding='utf-8').read()
    out=[]
    for p in re.split(r'<page ',h)[1:]:
        H=float(re.search(r'height="([\d.]+)"',p).group(1))
        L=[]
        for m in re.finditer(r'<line xMin="[\d.]+" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">(.*?)</line>',p,re.S):
            t=' '.join(re.findall(r'>([^<]*)</word>',m.group(3)))
            L.append((float(m.group(1)),float(m.group(2)),t))
        out.append((H,[l for l in L if l[1]<H-75]))
    return out
def sorunlar(sy):
    S=[]
    for i in range(len(sy)-1):
        H,L=sy[i]; H2,L2=sy[i+1]
        if not L or not L2: continue
        gap=(H-85)-max(b for a,b,t in L)
        ilk=min(L2,key=lambda l:l[0])
        m=re.match(r'Şekil (\d+\.\d+)\.',ilk[2])
        if gap>110 and m and ilk[0]>120:
            S.append((m.group(1),gap,ilk[0]-85))
    return S
def tx(e): return ''.join(e.itertext())
def baslik(e):
    ps=e.find(W+'pPr/'+W+'pStyle')
    return ps is not None and ps.get(W+'val','').startswith('Heading')
def uygula(S):
    F=B+'h/word/document.xml'; tr=etree.parse(F); body=tr.getroot().find(W+'body')
    n=0
    for no,gap,fh in S:
        els=list(body)
        cap=[i for i,e in enumerate(els) if e.tag==W+'p' and tx(e).startswith(f'Şekil {no}.')]
        if not cap: continue
        c=cap[0]; d=c-1
        if not els[d].findall('.//'+W+'drawing'): continue
        blok=[els[d],els[c]]
        j=c+1; aday=[]; ihtiyac=gap/21*85; top=0
        while j<len(els) and top<ihtiyac:
            e=els[j]
            if e.tag==W+'p' and re.match(r'Tablo \d',tx(e)) and j+1<len(els) and els[j+1].tag==W+'tbl':
                grup=[e,els[j+1]]; k=j+2
                while k<len(els) and els[k].tag==W+'p' and tx(els[k]).strip() and not baslik(els[k]) and re.search(r'<w:sz w:val="1[0-9]"',etree.tostring(els[k]).decode()) and not els[k].findall('.//'+W+'drawing'):
                    grup.append(els[k]); k+=1
                uz=len(els[j+1].findall('.//'+W+'tr'))*40*85/21
                aday+=grup; top+=uz; j=k; continue
            if e.tag!=W+'p' or baslik(e) or e.findall('.//'+W+'drawing') or re.match(r'(Şekil|Tablo) \d',tx(e)) or not tx(e).strip(): break
            aday.append(e); top+=len(tx(e)); j+=1
        if aday:
            son=aday[-1]
            for b in reversed(blok): son.addnext(b)
            print(f'  Şekil {no}: {len(aday)} paragraf öne alındı (boşluk {gap:.0f} pt)'); n+=1
        else:
            gerek=(fh+60-gap)*85/21; k=d-1; geri=[]; top=0
            while k>=0 and top<gerek:
                e=els[k]
                if e.tag!=W+'p' or baslik(e) or e.findall('.//'+W+'drawing') or re.match(r'(Şekil|Tablo) \d',tx(e)) or not tx(e).strip(): break
                geri.append(e); top+=len(tx(e)); k-=1
            if geri and top>=gerek:
                ilk=geri[-1]
                for b in blok: ilk.addprevious(b)
                print(f'  Şekil {no}: {len(geri)} paragrafın önüne alındı (boşluk {gap:.0f} pt)'); n+=1; continue
            capH=60; olcek=(gap-capH)/fh if fh>0 else 0
            if olcek>=0.85 and olcek<0.99:
                for ext in els[d].iter(WP+'extent',A+'ext'):
                    ext.set('cx',str(int(int(ext.get('cx'))*olcek))); ext.set('cy',str(int(int(ext.get('cy'))*olcek)))
                print(f'  Şekil {no}: %{olcek*100:.0f} ölçeklendi'); n+=1
            else: print(f'  Şekil {no}: dokunulmadı (boşluk {gap:.0f}, şekil {fh:.0f})')
    tr.write(F,xml_declaration=True,encoding='UTF-8',standalone=True); return n
for tur in range(3):
    sy=ciz(); S=sorunlar(sy); print('tur',tur,'sayfa',len(sy),'sorun',[(a,int(b)) for a,b,c in S])
    if not S or uygula(S)==0: break
