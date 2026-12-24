import re, json, html, sys, os, shutil, subprocess
B='/home/claude/tamb/'
def oku(f):
    d='/tmp/kd/'+os.path.basename(f)[:-5]; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    subprocess.run(['unzip','-q','-o',f,'-d',d],check=True); return d
# 1) eski numara -> metin (bir kez cikar, sonra sabit dosyadan oku)
KJ=B+'kaynak_eski_metin.json'
if not os.path.exists(KJ):
    E={int(k):v for k,v in json.load(open(B+'esle.json')).items()}; ters={v:k for k,v in E.items()}
    M={}
    for f,ek in [(B+'kaynaklar.docx',False),(B+'ek_baslik.docx',True)]:
        d=oku(f); x=open(d+'/word/document.xml',encoding='utf-8').read()
        for p in re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S):
            t=html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)',p)))
            m=re.match(r'\[eski no (\d+)\] (.*)',t) if ek else re.match(r'(\d+)\. (.*)',t)
            if m:
                n=int(m.group(1)); M[ters[n] if not ek else n]=m.group(2)
    json.dump(M,open(KJ,'w'),ensure_ascii=False,indent=0)
M={int(k):v for k,v in json.load(open(KJ)).items()}
print('eski kaynak',len(M),min(M),max(M))
S=json.load(open(B+'sira.json'))
E={o:i+1 for i,o in enumerate(S)}; json.dump({str(k):v for k,v in E.items()},open(B+'esle.json','w'))
atifsiz=[k for k in sorted(M) if k not in E]
print('atif alan',len(S),'atifsiz',atifsiz)
def yaz(f, girdiler):
    d=oku(f); X=d+'/word/document.xml'; x=open(X,encoding='utf-8').read()
    ps=re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S)
    sab=[p for p in ps if re.search(r'<w:sz w:val="20"/>',p)]
    tpl=sab[0]; bas=x.index(sab[0]); son=x.index(sab[-1])+len(sab[-1])
    yeni=''.join(re.sub(r'<w:t(?: [^>]*)?>[^<]*</w:t>','<w:t xml:space="preserve">'+html.escape(g,quote=False)+'</w:t>',tpl,count=1) for g in girdiler)
    x=x[:bas]+yeni+x[son:]; open(X,'w',encoding='utf-8').write(x)
    os.remove(f); subprocess.run(f'cd {d} && zip -qXrD {f} .',shell=True,check=True)
yaz(B+'kaynaklar.docx',[f'{i+1}. {M[o]}' for i,o in enumerate(S)])
#yaz(B+'ek_baslik.docx',[f'[eski no {o}] {M[o]}' for o in atifsiz] or ['(Atıf almayan kaynak yoktur.)'])
print('yazildi')
