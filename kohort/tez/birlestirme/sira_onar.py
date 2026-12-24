"""duzen.py sonrasi ilk gecis sirasi bozulduysa atiflari ve kaynakca sirasini yeniden kurar."""
import sys,json,re,html,subprocess
sys.path.insert(0,'/home/claude/tamb'); from atif import *
F='/home/claude/tamb/h/word/document.xml'; x=open(F,encoding='utf-8').read()
S=sirala(x,x.find('>KAYNAKLAR</w:t>'))
if S==list(range(1,len(S)+1)): print('sira zaten dogru'); sys.exit()
E={str(o):i+1 for i,o in enumerate(S)}; json.dump(E,open('/tmp/esle_onar.json','w'))
s=open('/home/claude/tamb/numarala.py').read().replace('/home/claude/tamb/esle.json','/tmp/esle_onar.json')
open('/tmp/numarala_onar.py','w').write(s); subprocess.run(['python3','/tmp/numarala_onar.py'],cwd='/home/claude/tamb',check=True)
x=open(F,encoding='utf-8').read(); k=x.find('>KAYNAKLAR</w:t>'); k2=x.find('EK. AÇIK KALAN İŞLER')
seg=x[k:k2]; metin={}
for m in re.finditer(r'(<w:t[^>]*>)(\d+)\. ([^<]*)</w:t>',seg): metin[int(m.group(2))]=m.group(3)
def rep(m):
    n=int(m.group(2)); eski=S[n-1]   # yeni n. sira eskiden S[n-1] numarali kaynakti
    return f'{m.group(1)}{n}. {metin[eski]}</w:t>'
seg=re.sub(r'(<w:t[^>]*>)(\d+)\. ([^<]*)</w:t>',rep,seg)
x=x[:k]+seg+x[k2:]; open(F,'w',encoding='utf-8').write(x)
S2=sirala(x,x.find('>KAYNAKLAR</w:t>')); print('onarildi',S2==list(range(1,len(S2)+1)))
