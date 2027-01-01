#!/usr/bin/env python3
"""Who said what about Alice Huang: makes tables/who_said_what.tsv from sources/quotations.tsv and tests the days and words of the post.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check nbc=FILE reuters=FILE fortune=FILE index=FILE   also looks up each quotation in a text that you saved yourself
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def days(): return (date.fromisoformat(SRC['nyt']['date']) - date.fromisoformat(SRC['nbc']['date'])).days
def table():
    a = [['date', 'who', 'named_in_public', 'what_it_is_about', 'exact_words', 'source', 'address']]
    a += [[q['date'], q['who'], q['named_in_public'], q['what_it_is_about'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']] for q in QUO]
    a[1:] = sorted(a[1:], key=lambda r: r[0]); return '\n'.join('\t'.join(r) for r in a) + '\n'
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/who_said_what.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    ok('days from the interview to the article', days(), 24); ok('quotations', len(QUO), 15)
    ok('the answer', words(2), 'No, not that I know of.'); ok('the second answer', words(6), "I'm not ruling in or out anything.")
    ok('the assessment', "the U.S. government's assessment that Ms. Huang had fed information to Beijing" in words(8), True)
    ok('the C.I.A. sentence is whole', 'sensitive national security information' in words(10), True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        with open(f'{ROOT}/tables/who_said_what.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
