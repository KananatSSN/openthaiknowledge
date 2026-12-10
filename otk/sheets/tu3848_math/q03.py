"""ข้อ 3 — with squares 8, 15 and 17 the product is 2(a²b² + b²c² + c²a²) − (a⁴ + b⁴ + c⁴) = 1022 − 578 = 444.

The answer is the value. ``check`` multiplies the four factors in floats."""

PARAMS = {'sq': (8, 15, 17)}
ANSWER = 444
VARIANTS = [{'sq': (9, 16, 25)}, {'sq': (5, 6, 7)}, {'sq': (2, 3, 4)}]
TOL = 1e-6


def solve(sq=(8, 15, 17)):
    a, b, c = sq
    return 2 * (a * b + b * c + c * a) - a * a - b * b - c * c


def check(sq=(8, 15, 17)):
    import math
    a, b, c = (math.sqrt(x) for x in sq)
    v = (a + b + c) * (a - b + c) * (a + b - c) * (-a + b + c)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
