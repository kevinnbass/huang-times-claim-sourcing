#!/usr/bin/env python3
"""Tests the quotations, the addresses, the days and the words on the card of this page.
  python3 build/count.py --check      exit 1 when something doesn't fit
Python 3, standard library only."""
import csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def text(p):
    with open(f'{ROOT}/{p}', encoding='utf-8') as f: return f.read()
def tsv(p): return list(csv.DictReader(text(p).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
bad = 0
def ok(what, good):
    global bad; bad += not good; print('OK ' if good else 'BAD', what)
page, alt, lim, card = text('README.md'), text('ALT.txt'), text('LIMITS.md'), json.loads(text('build/card.json')); src = {r['key']: r for r in tsv('sources.tsv')}
for q in tsv('sources/quotations.tsv'):
    ok(f"{q['source_key']}: {q['exact_words'][:60]}", any(q['exact_words'] in t for t in (page, lim))); ok(f"{q['source_key']}: same day as its paper", q['date'] == src[q['source_key']]['date'])
for k, r in src.items(): ok(f'{k}: its address stands on the page', r['address'] in page)
want = {'Financial Times': 'ft', 'The New York Times': 'nyt'}; cut = lambda p: p['text'].replace('==', '')
ok('two quotations on the card', len(card['passage']) == 2)
for p in card['passage']:
    k = next((v for n, v in want.items() if p['label'].startswith(n)), ''); q = [r for r in tsv('sources/quotations.tsv') if r['source_key'] == k and r['exact_words'] == cut(p)]
    ok(f"card: {cut(p)[:50]}: word for word a quotation of its paper", len(q) == 1); ok(f"card: the same words stand for the picture", f'"{cut(p)}"' in alt)
print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(bad > 0)
