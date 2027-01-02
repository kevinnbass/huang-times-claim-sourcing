#!/usr/bin/env python3
"""Draws CARD.png from sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"\u201c') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        top = y
        if who: s.t(L + 75, y, who, 92, INK2); y += 130
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
def card():
    c = Card(); q = lambda n: '"' + words(n) + '"'
    y = c.title(75, ["The C.I.A. chief never said yes.", 'The Times printed "Confirms".'], 236)
    c.t(L, y, 'Reagan National Defense Forum, December 5, 2026', 96, INK, 650); y += 140
    y = c.said(y, 'Bret Baier, Fox News:', q(1), 'Is that correct?', 100)
    y = c.said(y, 'C.I.A. Director John Ratcliffe:', q(2), "I don't want to give a classified answer", 128)
    y = c.said(y, 'Then, after a sentence on Chinese law for "any Chinese national":', '"' + words(5).split(", and that's why")[0] + '"', None, 108) + 22
    c.t(L, y, 'The New York Times, the same day', 96, INK, 650); y += 140
    y = c.said(y, 'Headline:', q(9), 'Broadly Confirms', 140)
    y = c.said(y, 'Further down:', q(10), 'While he answered more generally', 108) + 8
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
    for l in ("Ratcliffe didn't deny it either, and said that several agencies had supplied intelligence.", "The day after, the Attorney General on CBS: \"I don't even know that she is a spy, right?\"", "Sources: the forum's own recording; Memeorandum; The New York Times; CBS News."): c.t(L, y, l, 68, MUTE); y += 86
    i = c.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', i.size)
card()
