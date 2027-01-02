#!/usr/bin/env python3
"""The first version, the correction and the witnesses side by side: makes tables/side_by_side.tsv from sources/quotations.tsv and tests the words.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check inquirer=FILE macg=FILE ...   also looks up each quotation in a page or transcript that you saved yourself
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
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\xa0': ' '}))
    return ' '.join(re.sub(r"[^\w' ]+", ' ', s.lower()).replace(" '", ' ').replace("' ", ' ').split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/side_by_side.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    false, true = "You're not even speaking human", 'I want to say it in human words'
    ok('the first version has the insult', false in words(2), True)
    ok('the correction names both lines, the true one first', -1 < words(4).find(true) < words(4).find('not "' + false), True)
    ok('the corrected version has the line from the film', true in words(6) and false not in words(6), True)
    import datetime as d
    ok('days from the story to the correction', (d.date.fromisoformat(QUO[3]['date']) - d.date.fromisoformat(QUO[1]['date'])).days, 1)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved page', all(plain(x) in t for x in q['exact_words'].split('[...]')), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        with open(f'{ROOT}/tables/side_by_side.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
