"""ข้อ 14 — 80135264 and 69785423.

``check`` tries all digits; t holds the two numbers."""
from itertools import product

PARAMS = {'t': ('801A52B4', '6C785D23')}
ANSWER = 22
VARIANTS = [{'t': ('801A52B7', '6C785D23')}]


def solve(t=('801A52B4', '6C785D23')):
    def fill(s, small):
        free = sorted(set('0123456789') - set(s), reverse=not small)
        out = []
        for c in s:
            out.append(free.pop(0) if c.isalpha() else c)
        return sum(int(x) for x, c in zip(out, s) if c.isalpha())


    return fill(t[0], True) + fill(t[1], False)


def check(t=('801A52B4', '6C785D23')):
    best = []
    for a, b, c, d in product('0123456789', repeat=4):
        x = t[0].replace('A', a).replace('B', b)
        y = t[1].replace('C', c).replace('D', d)
        if len(set(x)) == len(set(y)) == 8:
            best.append((max(int(x), int(y)) - min(int(x), int(y)), int(a) + int(b) + int(c) + int(d)))
    return min(best)[1]

