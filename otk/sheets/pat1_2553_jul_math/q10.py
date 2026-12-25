"""ข้อ 10 — ก: to the 6th power, 2⁹ = 512 < 3⁸ = 6561: true. ข: log₂ ⅜ < −1 < log₃ ½: true.

The exponent 4/3 is ``e`` and the ⅜ is ``p``. The answer is (ก, ข). ``check`` compares whole numbers and powers."""
import math
from fractions import Fraction

PARAMS = {'e': Fraction(4, 3), 'p': Fraction(3, 8)}
ANSWER = (True, True)
VARIANTS = [{'e': Fraction(2, 3)}, {'p': Fraction(3, 4)}, {'e': Fraction(1, 2), 'p': Fraction(9, 10)}]


def solve(e, p):
    return 1.5 * math.log(2) < float(e) * math.log(3), math.log(p) / math.log(2) < -math.log(2) / math.log(3)


def check(e, p):
    n = 2 * e.denominator
    # with y = log₃ ½, log₂ p < y means p < 2^y
    lo, hi = -5.0, 0.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if 3 ** y < 0.5 else (lo, y)
    return 2 ** (3 * n // 2) < 3 ** int(e * n), float(p) < 2 ** lo
