"""ข้อ 14 — 5 9/15 − 2 3/10 = 3 3/10 m (option 2).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'white': '5 9/15', 'black': '2 3/10'}
ANSWER = 3.3
VARIANTS = [{'black': '1 1/2'}, {'white': '6 2/3'}, {'white': '4 1/4', 'black': '1 5/6'}]
TOL = 1e-9


def solve(white='5 9/15', black='2 3/10'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(white) - q(black)
    return int(v) if v.denominator == 1 else float(v)


def check(white='5 9/15', black='2 3/10'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(white) - q(black)
