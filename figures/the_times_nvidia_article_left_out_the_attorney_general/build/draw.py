#!/usr/bin/env python3
"""Draws CARD.png from sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, days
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
    c = Card(); q = lambda n: '"' + words(n).replace("'believe she is a Chinese intelligence asset.'", '\u2018believe she is a Chinese intelligence asset.\u2019') + '"'
    y = c.title(75, ["The Times's Nvidia story left out", "the Attorney General's doubt"], 236)
    c.t(L, y, 'NBC, "Meet the Press", December 6, 2026', 96, INK, 650); y += 135
    y = c.said(y, 'Kristen Welker:', q(1), None, 108)
    y = c.said(y, 'Attorney General Todd Blanche:', q(2), 'No, not that I know of.', 140)
    c.t(L + 75, y - 25, 'He said that what he knew about her came from a newspaper.', 76, INK2); y += 105
    y = c.said(y, 'Asked if he rules it out:', q(6), None, 140) + 15
    c.t(L, y, 'The New York Times, the same day', 96, INK, 650); y += 135
    y = c.said(y, 'It quoted the Attorney General on Alice Huang:', q(12), "I don't even know that she is a spy", 140) + 5
    m = f'{days()} days later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2; c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 180
    c.t(L, y, 'The New York Times, December 30, 2026, Part 2 on Nvidia', 96, INK, 650); y += 135
    y = c.said(y, None, q(8), "the U.S. government's assessment", 108) + 5
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
    for l in ("Part 2 doesn't name the Attorney General. It does print the doubts of President Trump", "and Jensen Huang. Being an asset and passing information are two questions.", "Sources: NBC News transcript; Memeorandum, December 6, 7 PM; The New York Times."): c.t(L, y, l, 70, MUTE); y += 86
    i = c.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', i.size)
card()
