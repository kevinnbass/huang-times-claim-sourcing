"""python3 -IB build/count.py : every headline on the card stands word for word in the table of headlines and on the page; the count of headlines with "spy" and "suspected"."""
import csv,sys
from datetime import date
from pathlib import Path
O=Path(__file__).resolve().parent.parent; q=lambda s:s.replace('\u2019',"'"); bad=[]
C=list(csv.DictReader(open(O/'tables/the_card.tsv',encoding='utf-8'),delimiter='\t',quoting=3)); H=list(csv.DictReader(open(O/'tables/the_headlines.tsv',encoding='utf-8'),delimiter='\t',quoting=3)); R=q((O/'README.md').read_text(encoding='utf-8')); A=q((O/'ALT.txt').read_text(encoding='utf-8'))
T={q(h['headline']):h for h in H}
for c in C:
    if c['outlet']!='The Times': continue
    w=q(c['words on the card'])
    if w not in T: bad.append('not in the table: '+w); continue
    if w not in R: bad.append('not on the page: '+w)
    if w not in A: bad.append('not in ALT: '+w)
    if T[w]['address']!=c['address']: bad.append('two addresses: '+w)
if len(H)!=13: bad.append(f'{len(H)} headlines')
d=lambda w:date.fromisoformat(T[w]['day']); n=(d('Nvidia Scandal Prompts Questions of What It Means to Be a Spy')-d("Rubio Warned Officials About Nvidia Chief's Entanglement With Chinese Spy")).days
if n!=5: bad.append(f'{n} days, the page says five')
if [h['headline'] for h in H if h['day']=='2026-11-08' and 'Suspected' in h['headline']]==[]: bad.append('the other headline of November 8 is missing')
print(len(H),'headlines,',sum('spy' in h['headline'].lower() for h in H),'with spy,',sum('suspected' in h['headline'].lower() for h in H),'with suspected'); [print('FAULT',b) for b in bad]; print('count: FAIL' if bad else 'count: PASS'); sys.exit(bool(bad))
