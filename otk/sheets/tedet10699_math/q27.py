"""ข้อ 27 — 16 + 8 + 2 + 1 = 27, with denominators that divide 32. The answer is the option number.

``check`` tries the four fractions; n is the 27."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'n': 27}
ANSWER = 3
VARIANTS = [{'n': 29}]


def solve(n=27):
    bits = [n >> k & 1 for k in range(4, -1, -1)]
    return bits.index(0) + 1 if sum(bits) == 4 else None


def check(n=27):
    o = (2, 4, 8, 16, 32)
    ok = [s for s in combinations(o, 4) if sum(Fraction(1, d) for d in s) == Fraction(n, 32)]
    return next(k for k, d in enumerate(o, 1) if d not in ok[0]) if len(ok) == 1 else None

