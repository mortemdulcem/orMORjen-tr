import re, collections
T=open('/tmp/rnd/t.txt',encoding='utf-8').read(); pages=T.split('\f')
ek=next(i for i,p in enumerate(pages) if 'EK. YAZIM NOTLARI' in p)
kay=next(i for i,p in enumerate(pages) if p.strip().startswith('KAYNAKLAR'))
body=pages[:kay]
def pg(rx,flags=0):
    out=[]
    for i,p in enumerate(body,1):
        for m in re.finditer(rx,p,flags): out.append((i,p[max(0,m.start()-50):m.end()+40].replace('\n',' ')))
    return out
# capraz atif: tablo/sekil var mi
full='\n'.join(body)
caps_t=set(re.findall(r'^Tablo (\d+\.\d+)\.',full,re.M)); caps_s=set(re.findall(r'^Şekil (\d+\.\d+)\.',full,re.M))
ref_t=set(re.findall(r'Tablo (\d+\.\d+)',full)); ref_s=set(re.findall(r'Şekil (\d+\.\d+)',full))
print('Atif var tablo yok:',sorted(ref_t-caps_t,key=lambda s:[int(x) for x in s.split('.')]))
print('Atif var sekil yok:',sorted(ref_s-caps_s,key=lambda s:[int(x) for x in s.split('.')]))
# metinde hic anilmayan tablo/sekil (yalniz baslikta)
cnt=collections.Counter(re.findall(r'(Tablo|Şekil) (\d+\.\d+)',full))
print('Metinde anılmayan:',[f'{a} {b}' for (a,b),n in cnt.items() if n<2])
# sira: basliklar sirali mi
for kind,caps in [('Tablo',re.findall(r'^Tablo (\d+)\.(\d+)\.',full,re.M)),('Şekil',re.findall(r'^Şekil (\d+)\.(\d+)\.',full,re.M))]:
    prev=(0,0); 
    for a,b in caps:
        a,b=int(a),int(b)
        if not ((a==prev[0] and b==prev[1]+1) or (a>prev[0] and b==1)): print('  sira bozuk',kind,prev,'->',(a,b))
        prev=(a,b)
# bolum basliklari ve bkz atiflari
heads=set(re.findall(r'^(\d+(?:\.\d+){1,3})\.\s+[A-ZÇĞİÖŞÜ]',full,re.M))
refs=re.findall(r'(?:bkz\.|Bölüm|bölümde|numaralı bölüm|alt bölüm)\s*\(?(\d+\.\d+(?:\.\d+)*)',full)
refs+=re.findall(r'(\d\.\d+(?:\.\d+)?)[’\']?(?:te|ta|de|da|teki|deki|daki|taki) (?:açıklan|tanımlan|veril|anlatıl|göster|özetlen|sunul|bildiril)',full)
print('Bilinmeyen bölüm atfı:',sorted(set(r for r in refs if r not in heads and not re.match(r'^\d\.\d+$',r) or (re.match(r'^\d\.\d+$',r) and r not in heads and not any(h.startswith(r+'.') for h in heads)))))
for lab,rx in [('400',r'\b400\b'),('yer tutucu',r'⟪'),('ırk',r'\bırk'),('siyah/beyaz',r'\b(siyah|beyaz|Siyah|Beyaz)\b'),('SPSS/MorphoJ',r'SPSS|MorphoJ'),('makine öğren',r'makine öğren'),('gelecek zaman tez',r'tezde \w+ecek|tezde \w+acak'),('Sonuç olarak',r'Sonuç olarak|Özetle|Özetlemek gerekirse'),('İngilizce kalıntı',r'\b(the|and|of|with)\b')]:
    r=pg(rx); print(f'\n== {lab}: {len(r)}'); [print('  s.',a,'|',b) for a,b in r[:12]]
