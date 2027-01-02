#!/usr/bin/env python3
"""Draws CARD.png from tables/the_places.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, P, sec
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#fbe38a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
END = 31 * 60 + 44
def card():
    c = Card(3750); y = c.head('The New York Times, The Daily, November 10, 2026', ['Spy first. The small print', 'came after the break.'], ['The show on Nvidia, minute by minute, in its YouTube version'])
    top, bot = y + 110, 3240; X = L + 330
    def at(s): return top + (bot - top) * s / END
    c.d.rectangle([X - 5, top - 62, X + 5, bot], fill=GREY)
    c.t(X - 60, top - 62, '0:00', 72, MUTE, 400, 'rm'); c.t(X - 60, bot, '31:44', 72, MUTE, 400, 'rm')
    last = top - 400
    for r in P:
        if r['on_the_card'] != 'yes': continue
        yy = at(sec(r['minute']))
        if r['the_words'] == 'break':
            ty = max(yy, last + 205); c.d.line([X + 5, yy, X + 160, ty], fill=GREY, width=5); c.d.rectangle([X + 160, ty - 2, R, ty + 2], fill=LINE); c.t(R, ty - 12, 'break', 84, MUTE, 600, 'rb'); last = ty - 110; continue
        hot = 'surveillance' in r['the_words']; col = ACCT if hot else INK
        ty = max(yy, last + 250); last = ty
        c.d.ellipse([X - 26, yy - 26, X + 26, yy + 26], fill=ACC if hot else INK); c.d.line([X + 26, yy, X + 160, ty], fill=GREY, width=5)
        c.t(X - 60, yy, r['minute'], 84, col, 700, 'rm')
        q = '"' + r['the_words'].rstrip('.') + '."' if r['the_words'].endswith('.') or hot else '"' + r['the_words'] + '"'
        size = 128
        while c.d.textlength(q, font=font('n', size, 650)) > R - X - 190: size -= 2
        if hot: w = c.d.textlength(q, font=font('n', size, 650)); c.d.rectangle([X + 178, ty - 78, X + 202 + w, ty + 74], fill=MARK)
        WHO = {'14:09': 'Reporter, on what she could have learned through Huang', '28:03': 'Reporter, asked: what if she got little out of Huang?'}
        c.t(X + 190, ty, q, size, INK, 650, 'lm', k='n'); c.t(X + 190, ty + 118, WHO.get(r['minute']) or r['who'].split(',')[0].capitalize() + (', ' + r['who'].split(', ')[1] if ', ' in r['who'] else ''), 72, INK2, 400, 'lm')
    c.foot(bot + 120, ['The reporter was summing up what U.S. intelligence had determined. China denies it.', 'Source: The Daily, "Secrets, Chips and Spycraft", words checked against the sound.']); c.save('CARD.png')
card()
