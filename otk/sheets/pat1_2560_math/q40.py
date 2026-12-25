"""ข้อ 40 — d = 5 and the sum telescopes to (√aₙ − 1)/5 = 3, so aₙ = 256 = 1 + 5(n − 1) and n = 52.

a₁ = 1, a₈ = ``a8`` and the sum is ``total``. ``check`` adds terms until the total is reached."""
import math
from fractions import Fraction

PARAMS = {'a8': 36, 'total': 3}
ANSWER = 52
VARIANTS = [{'total': 1}, {'total': 2}, {'a8': 22, 'total': 5}]


def solve(a8, total):
    d = Fraction(a8 - 1, 7)
    return ((1 + d * total) ** 2 - 1) / d + 1


def check(a8, total):
    d = (a8 - 1) // 7
    s, n = 0.0, 1
    while s < total - 1e-9 and n < 10 ** 5:
        s += 1 / (math.sqrt(1 + d * (n - 1)) + math.sqrt(1 + d * n))
        n += 1
    return n if abs(s - total) < 1e-9 else None
