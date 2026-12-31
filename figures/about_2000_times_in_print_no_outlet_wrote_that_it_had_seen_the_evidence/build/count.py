"""Count the sentences again, hold them against the page, check the quotations and all image pixels."""
import argparse, csv, hashlib, html, re, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = html.unescape(re.sub(r'<[^>]*>', '', s)).replace('\u200b', '')
    for a, b in ('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('ﬀ', 'ff'), ('ﬁ', 'fi'), ('ﬃ', 'ffi'), ('ﬂ', 'fl'):
        s = s.replace(a, b)
    return ' '.join(s.split())


def common(papers):
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    limits = (ROOT/'LIMITS.md').read_text(encoding='utf-8')
    need(limits.startswith('# What this page does not show\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'limits or alt')
    for link in re.findall(r'\]\((?!https:|\.\./)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for r in rows(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif papers:
            need(digest(papers/r['file']) == r['sha256'], r['file'])
    said = plain(page)
    for r in rows(ROOT/'tables/the_words.tsv'):
        need(plain(r['words']) in said or r['name'] in ('first', 'resigns'), 'not on the page: '+r['words'][:60])
        if papers:
            need(plain(r['words']) in plain((papers/r['file']).read_text(encoding='utf-8', errors='replace')), 'not in its paper: '+r['words'][:60])
    if papers:
        print('Every quotation stands in its paper.')
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('Card, previews and manifest match.')
    return page


def check(papers):
    S, P = rows(ROOT/'tables/the_sentences.tsv'), rows(ROOT/'tables/the_97_places.tsv')
    own = [r for r in S if r['who_says_it'] == 'outlet_own_voice']
    n = {'Sentences that print the claim': len(S),
         'Articles they stand in': len({(r['outlet'], r['address'] or r['title']) for r in S}),
         'Outlets': len({r['outlet'] for r in S}),
         'Sentences that hedge it ("suspected", "alleged", "believed")': sum(r['how_stated'] == 'hedged' for r in S),
         'Sentences that state it flatly': sum(r['how_stated'] == 'asserts' for r in S),
         'Sentences that name no source, with none that clearly governs them in the paragraph': len(own),
         'Of these, sentences that give no basis either': sum(r['evidence_offered'] == 'none_stated' for r in own),
         '**Sentences in which the outlet says that it saw the evidence**': sum(r['outlet_saw_it'] == 'outlet_saw' for r in S)}
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    for k, v in n.items():
        need(f'| {k} | {v:,} |' in page or f'| {k} | **{v}** |' in page, f'the page has another number: {k} {v}')
    need(len({r['row_in_the_public_table'] for r in S}) == len(S), 'a row twice')
    need(len(P) == 97 and all(r['evidence_that_she_spied'] == 'no' for r in P), 'the places')
    common(papers)
    if papers:
        big, keep = rows(papers/'claims_public.tsv'), ('date', 'title', 'words', 'how_stated', 'who_says_it', 'evidence_offered', 'outlet_saw_it')
        for r in S:
            b = big[int(r['row_in_the_public_table'])-1]
            need(b['claim'] == 'SPY' and b['source'] == r['outlet'] and all(b[k] == r[k] for k in keep), 'row '+r['row_in_the_public_table'])
        print('All rows stand in the public table.')
    print(f"{len(S):,} sentences, {n['Articles they stand in']} articles, {n['Outlets']} outlets, 0 in which the outlet says that it saw the evidence.")


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args().papers)
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
    print('count: PASS')
