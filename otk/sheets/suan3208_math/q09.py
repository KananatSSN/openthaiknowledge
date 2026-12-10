"""ข้อ 9 — the tag is 85% of cost and instalments add 20%: 1.02 × cost, a 2% profit (option 1).

The answer is the true statement. ``check`` prices a 100-baht item."""

from fractions import Fraction

PARAMS = {'below': 15, 'up': 20}
ANSWER = 1
VARIANTS = [{'below': 20, 'up': 25}, {'up': 10}, {'below': 10, 'up': 25}]


def solve(below=15, up=20):
    r = (1 - Fraction(below, 100)) * (1 + Fraction(up, 100)) * 100 - 100
    sts = [r == 2, r == 5, r == -2, r == -5]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(below=15, up=20):
    p = 100 * (100 - below) / 100 * (100 + up) / 100 - 100
    c = lambda x: abs(p - x) < 1e-9
    sts = [c(2), c(5), c(-2), c(-5)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
