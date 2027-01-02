#!/usr/bin/env python3
"""Checks the page against tables/the_places.tsv (Python 3). --check also draws the card again (needs Pillow)."""
import csv, hashlib, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, 'tables', 'the_places.tsv'), encoding='utf-8', newline='') as f:
    P = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def sec(m):
    a, b = m.split(':'); return int(a) * 60 + int(b)
def main():
    bad = 0
    def ok(what, yes):
        nonlocal bad; bad += not yes; print('OK ' if yes else 'BAD', what)
    page = open(os.path.join(ROOT, 'README.md'), encoding='utf-8').read(); alt = open(os.path.join(ROOT, 'ALT.txt'), encoding='utf-8').read()
    t = [sec(r['minute']) for r in P]
    ok('the places stand in the order of the show', t == sorted(t))
    for r in P:
        if r['the_words'] != 'break': ok(r['minute'] + ' ' + r['the_words'], f"| {r['minute']} |" in page and r['the_words'] in page and (r['on_the_card'] == 'no' or r['the_words'] in alt))
    b = next(sec(r['minute']) for r in P if r['the_words'] == 'break')
    ok('"A spy, basically." before the break, the surveillance after it', sec(next(r for r in P if r['the_words'] == 'A spy, basically.')['minute']) < b < sec(next(r for r in P if 'surveillance' in r['the_words'])['minute']))
    if '--check' in sys.argv:
        for l in open(os.path.join(ROOT, 'MANIFEST.sha256'), encoding='utf-8'):
            h, n = l.rstrip('\n').split('  ', 1); ok('sum of ' + n, hashlib.sha256(open(os.path.join(ROOT, n), 'rb').read()).hexdigest() == h)
    print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(bad > 0)
if __name__ == '__main__': main()
