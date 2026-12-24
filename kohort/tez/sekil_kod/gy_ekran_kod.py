# Slicer ekran goruntulerini okunur boyutta kirpip a/b panelli yeniden duzenler
from PIL import Image, ImageDraw, ImageFont
M='/home/claude/tamb/h/word/media/'
PX=118.11  # piksel/cm (300 dpi)
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',int(12/72*300))
C={'3_2':('image24.png',[(0,140,494,640),(498,456,918,820)]),
   '3_3':('image25.png',[(0,140,442,290),(448,62,893,445)]),
   '3_4':('image26.png',[(0,140,450,680),(454,456,894,820)]),
   '3_5':('image27.png',[(600,250,1180,650)]),
   '3_6':('image28.png',[(0,136,380,386),(380,560,1100,690)]),
   '3_8':('image30.png',[(0,142,444,322),(448,72,892,436)]),
   '3_9':('image31.png',[(0,142,444,332),(450,458,894,822)])}
GEN={'3_6':[9.5,15.5],'3_2':[10.5,8.0],'3_4':[10.5,8.0]}
for k,(f,crops) in C.items():
    im=Image.open(M+f).convert('RGB'); parts=[]
    for i,c in enumerate(crops):
        p=im.crop(c); 
        wcm=(GEN.get(k,[11.0,9.5])[i]) if len(crops)>1 else 13.0
        if k=='3_6' and i==1: wcm=14.6
        W=int(wcm*PX); H=int(p.height*W/p.width); parts.append(p.resize((W,H),Image.LANCZOS))
    Wt=int(15.5*PX); gap=int(0.35*PX); lab=60 if len(parts)>1 else 0
    Ht=sum(p.height for p in parts)+gap*(len(parts)-1)
    out=Image.new('RGB',(Wt,Ht),'white'); d=ImageDraw.Draw(out); y=0
    for i,p in enumerate(parts):
        x=(Wt-p.width)//2; out.paste(p,(x,y))
        if len(parts)>1: d.text((max(0,x-lab-10),y),'ab'[i],font=F,fill='black')
        y+=p.height+gap
    out.save(f'/home/claude/results/gy_sekil/Sekil_{k}.png',dpi=(300,300)); print(k,out.size, round(out.height/PX,1),'cm')
