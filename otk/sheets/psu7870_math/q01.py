"""ข้อ 1 — 40 pupils: red 12, pink 4, green 16, blue 8; two leave red and two leave green for pink: 10, 8, 14, 8, i.e. 25%, 20%,
35%, 20% (option 2).

The answer is the new percentages (red, pink, green, blue). ``moves`` are (from, to, count). ``check`` moves named pupils in a list."""

from fractions import Fraction

PARAMS = {'n': 40, 'pcts': (30, 10, 40, 20), 'moves': ((0, 1, 2), (2, 1, 2))}
ANSWER = (25, 20, 35, 20)
VARIANTS = [{'moves': ((0, 1, 2),)}, {'n': 20}, {'pcts': (25, 25, 25, 25)}]


def solve(n=40, pcts=(30, 10, 40, 20), moves=((0, 1, 2), (2, 1, 2))):
    c = [n * p // 100 for p in pcts]
    for a, b, k in moves:
        c[a] -= k
        c[b] += k
    out = [Fraction(x * 100, n) for x in c]
    return tuple(int(v) if v.denominator == 1 else float(v) for v in out)


def check(n=40, pcts=(30, 10, 40, 20), moves=((0, 1, 2), (2, 1, 2))):
    pupils = [i for i, p in enumerate(pcts) for _ in range(round(p * n / 100))]
    for a, b, k in moves:
        for _ in range(k):
            pupils[pupils.index(a)] = b
    out = [pupils.count(i) * 100 / n for i in range(len(pcts))]
    return tuple(int(v) if v == int(v) else v for v in out)
