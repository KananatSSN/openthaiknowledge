"""ข้อ 10 — 7 3/4 − 5 1/2 = 2 1/4 m (option 3).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'a': '5 1/2', 'b': '7 3/4'}
ANSWER = 2.25
VARIANTS = [{'a': '4 1/3'}, {'b': '9 1/8'}, {'a': '2 2/5', 'b': '6 1/2'}]
TOL = 1e-9


def solve(a='5 1/2', b='7 3/4'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(b) - q(a)
    return int(v) if v.denominator == 1 else float(v)


def check(a='5 1/2', b='7 3/4'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(b) - q(a)
