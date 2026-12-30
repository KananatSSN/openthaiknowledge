"""ข้อ 3 — 1 + 2 + 3 + 3.

``check`` strikes the stickers off one by one; s lists them, 4 four-sided, c circle, h heart, * star, with black, waves, dots or stripes."""
PARAMS = {'s': '4w 4s 4d 4s cs 4d 4b *w cd hs *b hw cs 4b 4s cs 4w hb *w 4d'}
ANSWER = 9
VARIANTS = [{'s': '4w 4s 4d 4s cs 4d 4b *w cd hs *b hw cs 4b 4s cs 4w hb *w 4d hb'}]


def solve(s='4w 4s 4d 4s cs 4d 4b *w cd hs *b hw cs 4b 4s cs 4w hb *w 4d'):
    t = s.split()
    return sum(t.count(x) for x in ('hb', '*w', '4d', 'cs'))


def check(s='4w 4s 4d 4s cs 4d 4b *w cd hs *b hw cs 4b 4s cs 4w hb *w 4d'):
    table = {}
    for shape, look in s.split():
        table[look, shape] = table.get((look, shape), 0) + 1
    return table['b', 'h'] + table['w', '*'] + table['d', '4'] + table['s', 'c']

