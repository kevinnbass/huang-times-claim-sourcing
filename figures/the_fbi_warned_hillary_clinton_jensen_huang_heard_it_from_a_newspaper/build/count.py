#!/usr/bin/env python3
"""Tests the quotations, the addresses and the days of this page.
  python3 build/count.py --check      exit 1 when something doesn't fit
Python 3, standard library only."""
import csv, json, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def text(p):
    with open(f'{ROOT}/{p}', encoding='utf-8') as f: return f.read()
def tsv(p): return list(csv.DictReader(text(p).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
bad = 0
def ok(what, good):
    global bad; bad += not good; print('OK ' if good else 'BAD', what)
page, alt, lim, card = text('README.md'), text('ALT.txt'), text('LIMITS.md'), json.loads(text('build/card.json')); src = {r['key']: r for r in tsv('sources.tsv')}
for q in tsv('sources/quotations.tsv'):
    ok(f"{q['source_key']}: {q['exact_words'][:60]}", any(q['exact_words'] in t for t in (page, alt, lim))); ok(f"{q['source_key']}: same day as its paper", q['date'] == src[q['source_key']]['date'])
for k, r in src.items(): ok(f'{k}: its address stands on the page', r['address'] in page)
for p in card['passage'] + json.loads(text('build/card_2.json'))['passage']:
    for w in (p.get('says') or p['text']).split('==')[1::2]: ok('marked on the card and in the words for it: ' + w[:50], w in alt)
ok('meeting of October 15, memo of October 22, 2015: seven days', (date(2015, 10, 22) - date(2015, 10, 15)).days == 7)
ok('released by the Justice Department on August 21, 2020', 'Aug. 21, 2020' in page)
print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(bad > 0)
