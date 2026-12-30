"""python3 -IB build/count.py : counts the 30 places again from the repository's research/claims_lines.tsv and holds table and page against them."""
import csv,re,sys
from collections import Counter
from pathlib import Path
O=Path(__file__).resolve().parent.parent; T=O.parent.parent/'research/claims_lines.tsv'
N={'unnamed_people':"people the Times doesn't name",'earlier_report':'the Times, quoting the Times','institution_conclusion':'a conclusion of U.S. intelligence, no agency named','material_described':'intelligence or a memo it describes'}
R=[r for r in csv.DictReader(open(T,encoding='utf-8'),delimiter='\t') if r['claim_a']==r['claim_b']=='spy' and r['mode_a']==r['mode_b']=='states' and r['stance_a']==r['stance_b']=='asserts' and r['basis_a']==r['basis_b']]
c=Counter(N[r['basis_a']] for r in R); # the program behind claims_lines.tsv cut two sentences in half, in the reports of November 7 and November 10; read whole in the articles, each pair is ONE sentence (found Dec. 20, 2026)
HALVES={'f52b1677a2ab':'92283a93ecd5','e396df620740':'d2741ef4005f'}
s=len({(r['page'],HALVES.get(r['sentence_id'],r['sentence_id'])) for r in R})
P=list(csv.DictReader(open(O/'tables/the_30_places.tsv',encoding='utf-8'),delimiter='\t')); bad=[]
if Counter(r['kind'] for r in P)!=c: bad.append('kinds differ')
if sorted(' '.join(r['quote'].split()) for r in R)!=sorted(r['the words'] for r in P): bad.append('words differ')
if [c[N[k]] for k in ('unnamed_people','earlier_report','institution_conclusion','material_described')]!=[int(x) for x in re.findall(r'^\| .*\| (\d+) \|$',(O/'README.md').read_text(),re.M)][:4]: bad.append('the page has other numbers')
if s!=22: bad.append(f'{s} sentences')
if len({r['page'] for r in R})!=11: bad.append('not all eleven reports')
print(len(R),'places',s,'sentences',dict(c)); [print('FAULT',b) for b in bad]; print('count: PASS' if not bad and len(R)==30 else 'count: FAIL'); sys.exit(bool(bad))
