"""ข้อ 22 — 9·10ᵐ numbers have ⌊log k⌋ = m, so the sum is 891·Σ m/10ᵐ = 891·10/81 = 110.

``c`` and ``b`` are the 99 and 100. ``check`` adds the first 99,999 terms one by one and then whole groups."""
from fractions import Fraction

PARAMS = {'c': 99, 'b': 100}
ANSWER = 110
VARIANTS = [{'b': 1000}, {'b': 50}, {'c': 5, 'b': 20}]


def solve(c, b):
    q = Fraction(10, b)
    return 9 * c * q / (1 - q) ** 2


def check(c, b):
    term = [c * m / b ** m for m in range(90)]
    total = sum(term[len(str(k)) - 1] for k in range(1, 10 ** 5))
    return total + sum((10 ** (m + 1) - 10 ** m) * term[m] for m in range(5, 90))
