"""ข้อ 3 — 4/5 > 3/4, so 25 4/5 > 25 3/4 (option 3).

The answer is the sign "<", "=" or ">" between a and b. ``check`` compares decimals."""

from fractions import Fraction

PARAMS = {'a': '25 4/5', 'b': '25 3/4'}
ANSWER = ">"
VARIANTS = [{'b': '25 5/6'}, {'a': '25 3/4'}, {'a': '7 2/3', 'b': '7 5/8'}]


def solve(a='25 4/5', b='25 3/4'):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    x, y = q(a), q(b)
    return "<" if x < y else (">" if x > y else "=")


def check(a='25 4/5', b='25 3/4'):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    x, y = q(a), q(b)
    return "<" if x < y - 1e-12 else (">" if x > y + 1e-12 else "=")
