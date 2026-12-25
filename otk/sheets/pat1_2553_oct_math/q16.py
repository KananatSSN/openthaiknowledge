"""ข้อ 16 — k²/(4k² − 1) = ¼ + ¼·1/(4k² − 1), and the second part has a finite sum: aₙ/n → ¼ and the limit is 4.

16 is ``c``. ``check`` compares two large n."""
import math
from fractions import Fraction

PARAMS = {'c': 16}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'c': 4}, {'c': 1}, {'c': 100}]


def solve(c):
    return Fraction(c, 4)


def check(c):
    f = lambda n: c * math.fsum(k * k / ((2 * k - 1) * (2 * k + 1)) for k in range(1, n + 1)) / n
    return 2 * f(20000) - f(10000)
