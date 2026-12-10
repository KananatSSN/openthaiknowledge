"""ข้อ 14 — family A (7 children, not more than seven) pays full price: 2p + 7c = 3200; family B gets 10% off the children: 3p + 13.5c
= 5700; c = 300 and p = 550.

The answer is (child, adult) ticket prices. ``check`` tries prices."""

from fractions import Fraction

PARAMS = {'a': (2, 7, 3200), 'b': (3, 15, 5700), 'off': 10, 'more_than': 7}
ANSWER = (300, 550)
VARIANTS = [{'a': (2, 7, 3300)}, {'b': (3, 15, 6000)}, {'off': 20, 'b': (3, 15, 5250)}]


def solve(a=(2, 7, 3200), b=(3, 15, 5700), off=10, more_than=7):
    def row(fam):
        ad, ch, pay = fam
        k = Fraction(100 - off, 100) if ch > more_than else Fraction(1)
        return Fraction(ad), ch * k, Fraction(pay)
    a1, c1, r1 = row(a)
    a2, c2, r2 = row(b)
    det = a1 * c2 - a2 * c1
    p = (r1 * c2 - r2 * c1) / det
    c = (a1 * r2 - a2 * r1) / det
    out = (c, p)
    return tuple(int(x) if x.denominator == 1 else float(x) for x in out)


def check(a=(2, 7, 3200), b=(3, 15, 5700), off=10, more_than=7):
    for c in range(1, 2000):
        for p in range(1, 3000):
            ok = True
            for ad, ch, pay in (a, b):
                k = (100 - off) / 100 if ch > more_than else 1.0
                if abs(ad * p + ch * c * k - pay) > 1e-9:
                    ok = False
                    break
            if ok:
                return (c, p)
    return None
