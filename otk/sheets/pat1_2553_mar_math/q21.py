"""ข้อ 21 — 35m + 50w = 40(m + w) gives 5m = 10w, m : w = 2 : 1.

``whole``, ``men`` and ``women`` are the means. The answer is m/w. ``check`` tries class sizes."""
from fractions import Fraction

PARAMS = {'whole': 40, 'men': 35, 'women': 50}
ANSWER = 2
VARIANTS = [{'whole': 45}, {'men': 30}, {'whole': 41}]


def solve(whole, men, women):
    return Fraction(women - whole, whole - men)


def check(whole, men, women):
    return next(Fraction(m, w) for n in range(2, 200) for m in range(1, n) for w in (n - m,) if men * m + women * w == whole * n)
