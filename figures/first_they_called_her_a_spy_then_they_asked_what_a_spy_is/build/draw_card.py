"""python3 -IB build/draw_card.py [OUT.png] : draws CARD.png from tables/the_card.tsv. --check draws it again and compares every pixel."""
import csv,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops
O_=Path(__file__).resolve().parent.parent
W=str(O_/'build/fonts')
def f(n,s,w):
    x=ImageFont.truetype(f'{W}/{n}.woff2',s); a=x.get_variation_axes()
    x.set_variation_by_axes([w if 'eight' in (q['name'].decode() if isinstance(q['name'],bytes) else q['name']) else min(max(q['default'],q['minimum']),q['maximum']) for q in a]); return x
P,K,G,O,L,B='#FBFAF6','#161616','#6B6862','#B23A1A','#D9D4C8','#2A5D84'
i=Image.new('RGB',(3000,3650),P); d=ImageDraw.Draw(i); m=140; X=640
def wrap(t,fo,w):
    o=[];c=''
    for z in t.split():
        if d.textlength((c+' '+z).strip(),font=fo)>w: o.append(c); c=z
        else: c=(c+' '+z).strip()
    return o+[c]
d.text((m,110),'THE NEW YORK TIMES ON JENSEN HUANG, 2026',font=f('inter',56,500),fill=G); d.line((m,205,3000-m,205),fill=L,width=4)
T=f('newsreader',184,600); d.text((m,235),'First they called her a spy.',font=T,fill=K); d.text((m,440),'Then they asked what a spy is.',font=T,fill=O)
C={'black':K,'red':O,'blue':B}
R=[(r['day'],r['words on the card'],C[r['color']],r['outlet']) for r in csv.DictReader(open(O_/'tables/the_card.tsv',encoding='utf-8'),delimiter='\t',quoting=3) if r['part']=='row']
LOW=[(r['day'],r['words on the card']) for r in csv.DictReader(open(O_/'tables/the_card.tsv',encoding='utf-8'),delimiter='\t',quoting=3) if r['part']=='below']
y=730; h=f('newsreader',112,600); q=f('inter',74,650)
for a,t,c,w in R:
    ls=wrap(t,h if w else f('inter',84,650),3000-m-X); top=y
    if c==O: d.rectangle((m-40,y-22,3000-m+40,y+len(ls)*122+34),fill='#F6E3D6')
    d.text((m,y+18),a,font=q,fill=c)
    for l in ls: d.text((X,y),l,font=h if w else f('inter',84,650),fill=c); y+=122
    y+=52
    if c!=O: d.line((m,y-20,3000-m,y-20),fill=L,width=3); y+=16
y+=40; d.line((m,y,3000-m,y),fill=K,width=5); y+=34
b=f('inter',70,600); r=f('inter',70,430)
for a,t in LOW:
    d.text((m,y),a,font=b,fill=K)
    for l in wrap(t,r,3000-m-X): d.text((X,y),l,font=r,fill=K); y+=92
    y+=30
y+=16; s=f('inter',50,400)
for l in wrap('Some officials read her contact with the agency as cooperation. The FBI is investigating; she had not been charged by Dec. 7. Huang was back on Nov. 23. Sources: The New York Times, headlines; Reuters; CBS News.',s,3000-2*m): d.text((m,y),l,font=s,fill=G); y+=68
i=i.crop((0,0,3000,y+70))
if '--check' in sys.argv:
    j=Image.open(O_/'CARD.png').convert('RGB'); ok=j.size==i.size and ImageChops.difference(i,j).getbbox() is None; print('SAME' if ok else 'DIFFERENT'); sys.exit(not ok)
i.save(sys.argv[1] if len(sys.argv)>1 else O_/'CARD.png'); print(i.size)
