"""ข้อ 40 — the cut corner is a tetrahedron on CB, CD, CF; with BC/AC = n/(m + n), CD/CE = m/(m + n) and CF/CG = 1/5 its share of
the box is mn/(30(m + n)²) = 1/128, i.e. 64mn = 15(m + n)²; the least coprime pair is 3, 5: m + n = 8.

The answer is the least m + n. ``solve`` scans sums; ``check`` scans coprime pairs and computes the volumes."""

from fractions import Fraction

PARAMS = {'cf': 1, 'fg': 4, 'ratio': 128}
ANSWER = 8
VARIANTS = [{'ratio': 120}, {'fg': 2, 'ratio': 72}, {'cf': 1, 'fg': 1, 'ratio': 48}]


def solve(cf=1, fg=4, ratio=128):
    from math import gcd
    k = Fraction(cf, cf + fg)
    for s in range(2, 500):
        for m in range(1, s):
            n = s - m
            if gcd(m, n) == 1 and Fraction(m * n, s * s) * k / 6 == Fraction(1, ratio):
                return s
    return None


def check(cf=1, fg=4, ratio=128):
    from math import gcd
    best = None
    for m in range(1, 300):
        for n in range(1, 300):
            if gcd(m, n) != 1:
                continue
            AC, CE, CG = m + n, m + n, cf + fg
            BC, CD, CF = n, m, cf
            if Fraction(BC * CD * CF, 6 * AC * CE * CG) == Fraction(1, ratio):
                best = m + n if best is None else min(best, m + n)
    return best
