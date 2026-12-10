"""ข้อ 13 — 3 2/5 − 3/10 = 3 1/10 m (option 1).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'a': '3 2/5', 'b': '3/10'}
ANSWER = 3.1
VARIANTS = [{'b': '7/10'}, {'a': '5 1/2'}, {'a': '2 3/4', 'b': '5/8'}]
TOL = 1e-9


def solve(a='3 2/5', b='3/10'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(a) - q(b)
    return int(v) if v.denominator == 1 else float(v)


def check(a='3 2/5', b='3/10'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(a) - q(b)
