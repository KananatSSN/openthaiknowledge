"""ข้อ 12 — (1/2 × 24) + (3 2/5 × 30) = 12 + 102 = 114 baht (option 1).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'m1': '1/2', 'p1': 24, 'm2': '3 2/5', 'p2': 30}
ANSWER = 114
VARIANTS = [{'p2': 40}, {'m1': '1 1/2'}, {'m1': '3/4', 'p1': 28, 'm2': '2 1/2', 'p2': 18}]
TOL = 1e-9


def solve(m1='1/2', p1=24, m2='3 2/5', p2=30):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(m1) * p1 + q(m2) * p2
    return int(v) if v.denominator == 1 else float(v)


def check(m1='1/2', p1=24, m2='3 2/5', p2=30):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(m1) * p1 + q(m2) * p2
