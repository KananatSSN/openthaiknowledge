"""ข้อ 21 — f″(−1) = −2a = 2 gives a = −1, and 1 + a/b = ½ gives b = 2. At x = 1: (1·3 − 0·2)/9 = ⅓.

``h`` and ``s`` are the ½ and 2. ``check`` takes the derivative numerically."""
from fractions import Fraction

PARAMS = {'h': Fraction(1, 2), 's': 2}
ANSWER = Fraction(1, 3)
TOL = 1e-6
VARIANTS = [{'h': Fraction(3, 4)}, {'h': Fraction(2, 3)}, {'s': 4}]


def solve(h, s):
    a = Fraction(-s, 2)
    b = a / (h - 1)
    x = a + b
    f, g = 1 + a / x, x * x + b
    return (-a / (x * x) * g - f * 2 * x) / (g * g)


def check(h, s):
    e = 1e-3
    second = lambda a: (a / (-1 + e) - 2 * a / -1 + a / (-1 - e)) / (e * e)
    a = round(s / second(1), 3)
    b = next(k / 12 for k in range(1, 1000) if abs(1 + a / (k / 12) - h) < 1e-9)
    q = lambda x: (1 + a / x) / (x * x + b)
    x = a + b
    return (8 * (q(x + e) - q(x - e)) - (q(x + 2 * e) - q(x - 2 * e))) / (12 * e)
