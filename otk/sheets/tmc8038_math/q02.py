"""ข้อ 2 — p = 1/7 ≈ 0.14, q = 10/7 ≈ 1.43 and r = 0.7, so q > r > p.

``check`` compares the products after clearing denominators; d is the 7 in 0.7."""
from fractions import Fraction

PARAMS = {'d': 7}
ANSWER = 'q > r > p'
VARIANTS = [{'d': 2}]


def solve(d=7):
    v = {'p': Fraction(1, d), 'q': Fraction(10, d), 'r': Fraction(d, 10)}
    return ' > '.join(sorted(v, key=v.get, reverse=True))


def check(d=7):
    v = {'p': 1 * 10, 'q': 10 * 10, 'r': d * d}             # all times 10d
    out = []
    while v:
        name = max(v, key=v.get)
        out.append(name)
        del v[name]
    return ' > '.join(out)

