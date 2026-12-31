import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
paper, ink, gray, rule = '#faf9f5', '#141413', '#4a4843', '#a59d8e'
navy, yellow = '#3d4a60', '#ffe27a'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


class Card:
    def __init__(self, h):
        self.im = Image.new('RGB', (W, h), paper)
        self.g = ImageDraw.Draw(self.im)
        self.h = h

    def text(self, x, y, s, n, w=500, c=ink, serif=False):
        b = self.g.textbbox((x, y), s, font=font(n, w, serif), anchor='ls')
        if b[2] > R+4 or b[3] > self.h or n < 44:
            raise ValueError('does not fit: '+s)
        self.g.text((x, y), s, font=font(n, w, serif), anchor='ls', fill=c)
        return b[2]

    def passage(self, x, y, s, n, wide, mark, gap=1.4, w=480):
        """words of a paper, set in our type, the marked part on yellow; gives the next free line"""
        f, hot, at, cur, lines = font(n, w, True), [(s.index(m), s.index(m)+len(m)) for m in mark], 0, 0, [[]]
        for word in s.split(' '):
            i = s.index(word, at)
            at = i+len(word)
            z = self.g.textlength(word, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((word, cur, z, any(a <= i < b or a < at <= b for a, b in hot)))
            cur += z+self.g.textlength(' ', font=f)
        for k, l in enumerate(lines):
            yy = y+round(k*n*gap)
            for a, (word, xx, z, h) in enumerate(l):
                if h:
                    to = l[a+1][1] if a+1 < len(l) and l[a+1][3] else xx+z+10
                    self.g.rectangle((x+xx-10, yy-round(n*.86), x+to, yy+round(n*.3)), fill=yellow)
            for word, xx, z, h in l:
                self.g.text((x+xx, yy), word, font=f, anchor='ls', fill=ink)
        return y+round((len(lines)-1)*n*gap)


def draw():
    rows = table('the_sentences')
    n, seen = len(rows), sum(r['outlet_saw_it'] == 'outlet_saw' for r in rows)
    said = {r['name']: r['words'] for r in table('the_words')}
    if not 1950 <= n <= 2050 or seen:
        raise ValueError('the title does not fit the table')
    c = Card(2490)
    c.text(L, 210, 'About 2,000 times in print.', 150, 640, serif=True)
    c.text(L, 385, 'No outlet wrote: we saw the evidence.', 150, 640, serif=True)
    c.text(L, 500, 'The claim that a woman close to Nvidia’s CEO spied for China, October 29 to November 14, 2026', 60, 500, gray)
    c.text(L, 690, 'Sentences that print the claim', 66, 600)
    c.g.rectangle((L, 725, 2060, 885), fill=navy)
    c.text(2105, 850, 'about 2,000', 128, 620, serif=True)
    c.text(L, 1030, 'Sentences in which the outlet says that it saw the evidence', 66, 600)
    c.text(L, 1200, str(seen), 160, 620, serif=True)
    c.g.rectangle((L, 1300, R, 2110), fill='#ffffff', outline=rule, width=4)
    c.text(L+70, 1420, 'What Reuters told its readers on November 10', 66, 600)
    c.passage(L+70, 1615, said['reuters'], 146, R-L-140, ['could not independently verify the intelligence allegation,'])
    for k, s in enumerate(('Counted in the coverage that could be saved: 897 articles of 286 outlets. “Suspected” and “alleged” count, too.',
                           'An outlet can have seen something and not write it. The count doesn’t say whether the claim is true.',
                           'Reuters, November 10, 2026, set in our type.')):
        c.text(L, 2240+k*86, s, 50, 450, gray)
    return c.im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (1000, 390):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.LANCZOS)


if __name__ == '__main__':
    for name, im in pictures():
        im.save(ROOT/name)
