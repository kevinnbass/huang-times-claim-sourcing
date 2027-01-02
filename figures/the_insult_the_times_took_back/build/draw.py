#!/usr/bin/env python3
"""Draws CARD.png from sources/quotations.tsv and sources/inquirer_passage.png (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 4600, ('runs out', txt, b)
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
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        top = y
        if who: s.t(L + 75, y, who, 92, INK2); y += 130
        y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
def card():
    c = Card(); q = lambda n: '"' + words(n) + '"'
    y = c.title(75, ['The Times put an insult in Huang\'s', 'mouth, then took it back'], 226) - 10
    c.t(L, y, 'The New York Times, November 20, 2026', 96, INK, 650); y += 122
    c.t(L, y, "On a panel with Arthur Mensch of France's Mistral. Reprint: The Philadelphia Inquirer", 66, INK2); y += 118
    p = Image.open(f'{ROOT}/sources/inquirer_passage.png').convert('RGB'); w = 1900; p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS)
    c.d.rectangle([L + 60, y, L + 150 + w, y + p.height + 70], fill='#ffffff', outline=LINE, width=4); c.i.paste(p, (L + 60 + 45, y + 35)); c.d.rectangle([L, y, L + 16, y + p.height + 70], fill=ACC); y += p.height + 70 + 62
    c.t(L, y, "The Times's own correction, November 21, 2026", 96, INK, 650); y += 138
    y = c.said(y, None, words(4), '"I want to say it in human words,"', 124) + 32
    c.t(L, y, 'The film of the scene', 96, INK, 650); y += 138
    y = c.said(y, 'Huang:', '"... I want to say it in, in human words. Can, can I do that?"', 'Can, can I do that?"', 108) + 4
    y = c.said(y, 'Mensch:', q(15), q(15), 108) + 10
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 28
    for l in ("Before that Huang made fun of the accent. The film is a cut of 2:27. This is about", 'one quotation, not about the rest of the story.', 'Sources: The Philadelphia Inquirer; The New York Times; MacGeneration (film).'): c.t(L, y, l, 64, MUTE); y += 82
    i = c.i.crop((0, 0, W, y + 28)); print(i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', i.size)
card()
