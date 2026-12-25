"""ข้อ 6 — 1 + 2² = 5 and 1 + 3² = 10. 2 arccot 2 has sine 4/5 and cosine 3/5, so the last sine is 24/25: 15 + 25/24 = 385/24.

a, b, c are the 2, 3, 2 and ``cos`` is the 3/5. ``check`` evaluates the angles."""
import math
from fractions import Fraction

PARAMS = {'a': 2, 'b': 3, 'c': 2, 'cos': (3, 5)}
ANSWER = Fraction(385, 24)
VARIANTS = [{'a': 1}, {'c': 3}, {'b': 4, 'cos': (5, 13)}]


def solve(a, b, c, cos):
    s2, c2 = Fraction(2 * c, c * c + 1), Fraction(c * c - 1, c * c + 1)
    s, k = Fraction(math.isqrt(cos[1] ** 2 - cos[0] ** 2), cos[1]), Fraction(*cos)
    return 1 + a * a + 1 + b * b + 1 / (s2 * k + c2 * s)


def check(a, b, c, cos):
    arccot = lambda v: math.pi / 2 - math.atan(v)
    return (1 / math.cos(math.atan(a)) ** 2 + 1 / math.sin(arccot(b)) ** 2
            + 1 / math.sin(2 * arccot(c) + math.acos(cos[0] / cos[1])))
