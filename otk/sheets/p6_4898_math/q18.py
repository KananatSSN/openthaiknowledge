"""ข้อ 18 — 36.10 − 12.46 = 23.64 m (option 4).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'a': '12.46', 'b': '36.10'}
ANSWER = 23.64
VARIANTS = [{'a': '20.5'}, {'b': '40.25'}, {'a': '3.75', 'b': '9.4'}]
TOL = 1e-9


def solve(a='12.46', b='36.10'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(b) - q(a)
    return int(v) if v.denominator == 1 else float(v)


def check(a='12.46', b='36.10'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(b) - q(a)
