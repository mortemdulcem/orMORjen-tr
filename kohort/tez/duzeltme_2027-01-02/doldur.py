import json,re
L=json.load(open('liste.json')); R=json.load(open('sayfa.json'))
vals=R['toc']+[p for (k,_),p in zip(L['kap'],R['kap']) if k=='T']+[p for (k,_),p in zip(L['kap'],R['kap']) if k=='S']
F='h/word/document.xml'; x=open(F,encoding='utf-8').read()
cut=x.find('w:fmt="lowerRoman"'); reg=x[:cut]
it=iter(vals); n=[0]
def f(m):
    p=m.group(0)
    if 'w:leader="dot"' not in p: return p
    n[0]+=1; v=next(it)
    return re.sub(r'(<w:t xml:space="preserve">)([^<]*)(</w:t>)(?!.*<w:t )', lambda mm: mm.group(1)+v+mm.group(3), p, count=1, flags=re.S)
reg=re.sub(r'<w:p>(?:(?!<w:p>).)*?</w:p>',f,reg,flags=re.S)
assert n[0]==len(vals); open(F,'w',encoding='utf-8').write(reg+x[cut:]); json.dump(vals,open('vals.json','w')); print('dolduruldu',n[0])
