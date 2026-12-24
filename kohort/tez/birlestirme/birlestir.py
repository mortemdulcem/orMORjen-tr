import copy, sys
from docx import Document
from docxcompose.composer import Composer
from docx.enum.text import WD_BREAK
T='/home/claude/tam/'
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def kes(f, hangisi):
    d=Document(T+f+'.docx'); body=d.element.body
    els=[e for e in body if e.tag!=W+'sectPr']
    idx=next((i for i,e in enumerate(els) if e.tag==W+'p' and 'YAZIM NOTLARI' in ''.join(e.itertext())),None)
    if idx is None: return d if hangisi=='ana' else None
    # bos sayfa sonu paragrafini da notlara al
    while idx>0 and els[idx-1].tag==W+'p' and not ''.join(els[idx-1].itertext()).strip(): idx-=1
    rm = els[idx:] if hangisi=='ana' else els[:idx]
    for e in rm: body.remove(e)
    return d
def sayfa_sonu(doc):
    p=doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
bolum=['01_Giris','02_Genel','03_Gerec_ve_Yontem','04_Bulgular','05_Tartisma','06_Sonuc']
master=kes(bolum[0],'ana'); C=Composer(master)
for f in bolum[1:]:
    sayfa_sonu(master); C.append(kes(f,'ana'))
sayfa_sonu(master); C.append(Document('kaynaklar.docx'))
sayfa_sonu(master); C.append(Document(T+'07_Ozgecmis.docx'))
sayfa_sonu(master); C.append(Document('ek_baslik.docx'))
for f in bolum[:3]:
    n=kes(f,'not')
    if n is not None: C.append(n)
on=[]
for f in ['00_Tesekkur','00a_Ozet','00b_Abstract']:
    d=Document(T+f+'.docx'); sayfa_sonu(d); on.append(d)
idx=0
for d in on:
    n=len([e for e in d.element.body if e.tag!=W+'sectPr'])
    C.insert(idx,d); idx+=n
C.save(sys.argv[1]); print('kaydedildi')
