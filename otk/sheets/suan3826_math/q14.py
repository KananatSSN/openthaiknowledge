"""ข้อ 14 — A sells at 1,800 for a 25% profit, so it cost 1,440 and B cost 1,200; B sells at 3,000 × 0.9 × 0.9 = 2,430: the profit
on two A and one B is 2 × 360 + 1,230 = 1,950 baht.

The answer is the total profit. ``check`` tries costs."""

from fractions import Fraction

PARAMS = {'pa': 2400, 'da': 25, 'pb': 3000, 'db': (10, 10), 'more': 20, 'prof': 25}
ANSWER = 1950
VARIANTS = [{'pa': 2000}, {'db': (10, 20)}, {'more': 25}]


def solve(pa=2400, da=25, pb=3000, db=(10, 10), more=20, prof=25):
    sa = Fraction(pa * (100 - da), 100)
    ca = sa * 100 / (100 + prof)
    cb = ca * 100 / (100 + more)
    sb = Fraction(pb)
    for d in db:
        sb = sb * (100 - d) / 100
    v = 2 * (sa - ca) + (sb - cb)
    return int(v) if v.denominator == 1 else float(v)


def check(pa=2400, da=25, pb=3000, db=(10, 10), more=20, prof=25):
    sa = pa - pa * da / 100
    ca = next(c / 100 for c in range(1, 10 ** 7) if abs(c / 100 * (1 + prof / 100) - sa) < 1e-9)
    cb = ca / (1 + more / 100)
    sb = pb
    for d in db:
        sb -= sb * d / 100
    v = 2 * (sa - ca) + (sb - cb)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
