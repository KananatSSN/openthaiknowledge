"""ข้อ 19 — 112.75 + 76.50 = 189.25 baht (option 2).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'a': '76.50', 'b': '112.75'}
ANSWER = 189.25
VARIANTS = [{'a': '80.25'}, {'b': '100'}, {'a': '12.5', 'b': '7.75'}]
TOL = 1e-9


def solve(a='76.50', b='112.75'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(a) + q(b)
    return int(v) if v.denominator == 1 else float(v)


def check(a='76.50', b='112.75'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(a) + q(b)
