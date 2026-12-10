"""ข้อ 20 — 283.50 ÷ 9 = 31.5 baht per kg (option 4).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'total': '283.50', 'kg': 9}
ANSWER = 31.5
VARIANTS = [{'kg': 7}, {'total': '450'}, {'total': '96.6', 'kg': 6}]
TOL = 1e-9


def solve(total='283.50', kg=9):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(total) / kg
    return int(v) if v.denominator == 1 else float(v)


def check(total='283.50', kg=9):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(total) / kg
