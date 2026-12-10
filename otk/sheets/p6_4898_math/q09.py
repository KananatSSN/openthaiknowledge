"""ข้อ 9 — 12 1/2 − (1 2/5 + 1 3/4) = 9 7/20 m (option 4).

The answer is the value. The item asks for the number sentence; the answer records its value. ``check`` works in decimals."""

from fractions import Fraction

PARAMS = {'total': '12 1/2', 'a': '1 2/5', 'b': '1 3/4'}
ANSWER = 9.35
VARIANTS = [{'total': '15'}, {'a': '2 1/5'}, {'total': '8 3/4', 'a': '1 1/2', 'b': '2 1/8'}]
TOL = 1e-9


def solve(total='12 1/2', a='1 2/5', b='1 3/4'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    v = q(total) - (q(a) + q(b))
    return int(v) if v.denominator == 1 else float(v)


def check(total='12 1/2', a='1 2/5', b='1 3/4'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    return q(total) - q(a) - q(b)
