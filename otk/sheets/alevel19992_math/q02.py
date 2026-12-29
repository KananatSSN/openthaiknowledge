"""ข้อ 2 — √(6⁴) = 36 and ((−6)⁵)^(2/5) = (−6)² = 36, and ⁶√(3⁶) = 3, so the value is 1 + 3 = 4.

``check`` takes the fifth root of the negative number by its sign."""
import math

PARAMS = {'a': 6, 'b': 3, 'm': 4}
ANSWER = 4
VARIANTS = [{'a': 2}, {'b': 5}, {'a': 3, 'm': 2}]


def solve(a=6, b=3, m=4):
    # √(aᵐ)/((−a)⁵)^(2/5) + ⁶√((−b)⁴·b²)
    return a ** (m / 2 - 2) + b


def check(a=6, b=3, m=4):
    inner = (-a) ** 5
    fifth = math.copysign(math.exp(math.log(abs(inner)) / 5), inner)
    return math.sqrt(a ** m) / (fifth * fifth) + math.exp(math.log((-b) ** 4 * b ** 2) / 6)
