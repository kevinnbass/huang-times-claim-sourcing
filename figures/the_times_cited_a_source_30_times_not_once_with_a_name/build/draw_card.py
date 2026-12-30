"""python3 -IB build/draw_card.py [OUT.png] : draws CARD.png from tables/the_30_places.tsv, one square a place. --check draws it again and compares it with CARD.png."""
import csv,sys,collections
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops
O_=Path(__file__).resolve().parent.parent; W=str(O_/'build/fonts')
N={"people the Times doesn't name":'unnamed_people','the Times, quoting the Times':'earlier_report','a conclusion of U.S. intelligence, no agency named':'institution_conclusion','intelligence or a memo it describes':'material_described'}
c=collections.Counter(N[r['kind']] for r in csv.DictReader(open(O_/'tables/the_30_places.tsv',encoding='utf-8'),delimiter='\t')); assert sum(c.values())==30, c
rows=[('People the Times doesn\'t name',c['unnamed_people']),('The Times, quoting the Times',c['earlier_report']),('"U.S. intelligence", no agency named',c['institution_conclusion']),('Intelligence or a memo it describes',c['material_described']),('A named person, or an agency on the record',c['named_on_record']+c['institution_on_record'])]
assert [n for _,n in rows]==[13,7,6,4,0]
def f(n,s,w):
    x=ImageFont.truetype(f'{W}/{n}.woff2',s)
    try:
        a=x.get_variation_axes(); x.set_variation_by_axes([ (w if b'eight' in (q.get('name') or b'') or q.get('name') in('Weight',b'Weight') else min(max(q['default'],q['minimum']),q['maximum'])) for q in a])
    except Exception as e: print('axes',e)
    return x
P='#FBFAF6'; K='#161616'; G='#6B6862'; O='#B23A1A'; L='#D9D4C8'
i=Image.new('RGB',(3000,3700),P); d=ImageDraw.Draw(i); m=140
d.text((m,120),'JENSEN HUANG IN THE NEW YORK TIMES, OCT. 29 TO NOV. 12, 2026',font=f('inter',56,500),fill=G); d.line((m,215,3000-m,215),fill=L,width=4)
T=f('newsreader',184,600); d.text((m,250),'The Times cited a source 30 times.',font=T,fill=K); d.text((m,470),'Not once with a name.',font=T,fill=O)
d.text((m,740),'Who says that the woman worked for Chinese intelligence?',font=f('inter',74,500),fill=K); d.text((m,835),'One square is one place in the eleven reports, 30 places in 24 sentences.',font=f('inter',62,400),fill=G)
y=980
for t,n in rows:
    d.text((m,y),t,font=f('inter',76,650),fill=K if n else O); x=m
    for k in range(n): d.rectangle((x,y+110,x+150,y+260),fill=O if 'quoting' not in t else '#2A5D84'); x+=172
    d.text((x+30 if n else m,y+95),str(n),font=f('newsreader',170,650),fill=(O if 'quoting' not in t else '#2A5D84')); y+=342
d.line((m,y-10,3000-m,y-10),fill=K,width=5)
d.text((m,y+25),'The Attorney General, Dec. 6, 2026:',font=f('inter',68,600),fill=K); d.text((m,y+115),'"I don\'t even know that she is a spy"',font=f('newsreader',132,600),fill=O)
d.text((m,y+290),'CIA Director Ratcliffe, the day before, spoke of "national security concerns".',font=f('inter',62,600),fill=K); d.text((m,y+372),'The FBI is investigating. She hasn\'t been charged.',font=f('inter',62,600),fill=K); y+=170
s=f('inter',50,400); d.text((m,y+330),'Unnamed sources can be right. Counted: the places that state the claim, as two readers filed them.',font=s,fill=G); d.text((m,y+400),'Sources: the eleven reports; CBS News, Dec. 6, 2026; Fox Business, Dec. 5 and 6, 2026.',font=s,fill=G)
i=i.crop((0,0,3000,y+500))
if '--check' in sys.argv:
    j=Image.open(O_/'CARD.png').convert('RGB'); ok=j.size==i.size and ImageChops.difference(i,j).getbbox() is None; print('SAME' if ok else 'DIFFERENT'); sys.exit(not ok)
i.save(sys.argv[1] if len(sys.argv)>1 else O_/'CARD.png'); print(i.size)
