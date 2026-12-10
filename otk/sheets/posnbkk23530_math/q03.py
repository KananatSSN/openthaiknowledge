"""ข้อ 3 — raise both sides: 15^(x+13) = (3⁴·5^(2 + y/2))^(x+1); the exponents of 3 give x + 13 = 4(x + 1), x = 3, and of 5 give 16 = 4(2 + y/2),
y = 4: x + y = 7.

The answer is x + y for 2025 = 3^e3·5^e5 and the shifts 1 and k. ``check`` tries small x, y with logarithms."""

from fractions import Fraction

PARAMS = {'e3': 4, 'e5': 2, 'k': 13}
ANSWER = 7
VARIANTS = [{'k': 7}, {'e3': 3, 'k': 9}, {'e5': 1, 'k': 10}]


def solve(e3=4, e5=2, k=13):
    x = Fraction(k - e3, e3 - 1)
    y = 2 * ((x + k) / (x + 1) - e5)
    v = x + y
    return int(v) if v.denominator == 1 else float(v)


def check(e3=4, e5=2, k=13):
    import math
    for x in range(1, 200):
        for y in range(1, 400):
            lhs = math.log(15) / (x + 1)
            rhs = (e3 * math.log(3) + (e5 + y / 2) * math.log(5)) / (x + k)
            if abs(lhs - rhs) < 1e-12:
                return x + y
    return None
