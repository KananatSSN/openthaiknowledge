"""ข้อ 22 — A = 4 and B = 3; the value is −8x⁸y¹⁵. The answer is the option number.

``check`` puts numbers in the expression; o lists the options as (factor, power of x, power of y)."""
from fractions import Fraction

PARAMS = {'o': ((-2, 6, 15), (-8, 8, 15), (2, 8, 15), (4, 8, 15), (8, 8, 18))}
ANSWER = 2
VARIANTS = [{'o': ((-2, 6, 15), (2, 8, 15), (4, 8, 15), (-8, 8, 15), (8, 8, 18))}]


def solve(o=((-2, 6, 15), (-8, 8, 15), (2, 8, 15), (4, 8, 15), (8, 8, 18))):
    A, B = Fraction(7 + 1, 2), Fraction(7 - 1, 2)
    return o.index((6 ** int(B) // (-3) ** int(B), B + 2 * A - B, 2 * B + A * B - B)) + 1


def check(o=((-2, 6, 15), (-8, 8, 15), (2, 8, 15), (4, 8, 15), (8, 8, 18))):
    A, B = next((a, b) for a in range(1, 13) for b in range(1, 13) if a * b == 12 and a + b == 7 and a - b == 1)
    value = lambda x, y: Fraction((6 * x * y * y) ** B * (x * x * y ** B) ** A, (-3 * x * y) ** B)
    ok = [k for k, (f, m, n) in enumerate(o, 1) if all(value(x, y) == f * x ** m * y ** n for x in (1, 2, 3) for y in (1, 2, 5))]
    return ok[0] if len(ok) == 1 else None

