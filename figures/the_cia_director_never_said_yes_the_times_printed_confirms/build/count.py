#!/usr/bin/env python3
"""Question, answer and headline side by side: makes tables/side_by_side.tsv from sources/quotations.tsv and tests the words.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check redstate=FILE cbs=FILE ...   also looks up each quotation in a page or transcript that you saved yourself (ums and doubled words don't count)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def table():
    a = [['date', 'who', 'what_it_is_about', 'exact_words', 'source', 'address']]
    a += [[q['date'], q['who'], q['what_it_is_about'], q['exact_words'], SRC[q['source_key']]['source'], SRC[q['source_key']]['address']] for q in QUO]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-', '\xa0': ' '}))
    s = re.sub(r'(?i)\b(?:um|uh)\b,?', ' ', s)                                   # the recording has every um and doubled word
    s = re.sub(r'[^a-z0-9\' ]+', ' ', s.lower())
    w = []
    for x in s.split():
        if not w or w[-1] != x: w.append(x)
    w = [x for x, n in zip(w, w[1:] + ['']) if not (n != x and n.startswith(x + "'") )]      # a false start: "it, it's"
    return ' '.join(w)
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/side_by_side.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    said = [q for q in QUO if q['who'] == 'C.I.A. Director John Ratcliffe']
    ok('answers of the director', len(said), 6)
    ok('answers that hold her name', sum('Alice' in q['exact_words'] for q in said), 0)
    ok('the headline says "Confirms"', 'Confirms' in words(9), True)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved page', plain(q['exact_words']).rstrip('.') in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        with open(f'{ROOT}/tables/side_by_side.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
