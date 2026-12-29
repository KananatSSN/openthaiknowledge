"""ข้อ 9 — 9 − 6 + t = 5 gives t = 2, so the last option is the false one.

``check`` tries every triple of 3-member subsets."""
from itertools import combinations, product

PARAMS = {'ask': False}
ANSWER = '4'
VARIANTS = [{'ask': True}]


def solve(ask=False):
    t = 5 - 9 + 6
    values = (3 + 3 - 2, 3 + 2 - t, 2 + 2 - t, t)
    return ', '.join(str(i) for i, (v, s) in enumerate(zip(values, (4, 3, 2, 1)), 1) if (v == s) == ask)


def check(ask=False):
    threes, seen = [set(c) for c in combinations(range(1, 6), 3)], set()
    for a, b, c in product(threes, repeat=3):
        if len(a & b) == len(b & c) == len(a & c) == 2 and len(a | b | c) == 5:
            truth = (len(a | b) == 4, len(a | (b & c)) == 3, len(a & (b | c)) == 2, len(a & b & c) == 1)
            seen.add(', '.join(str(i) for i, v in enumerate(truth, 1) if v == ask))
    out, = seen
    return out
