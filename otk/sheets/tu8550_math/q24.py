"""ข้อ 24 — the two cube roots multiply to ∛(3√3) = √3 and their cubes add to 12, so x³ = 12 + 3√3 x and x³ − 3√3x + 3 = 15.

The answer is the value. ``check`` evaluates the cube roots in floats."""

PARAMS = {'a': 6, 'k': 3}
ANSWER = 15
VARIANTS = [{'a': 7}, {'a': 8}, {'a': 10}]
TOL = 1e-6
NOTE = 'Variants change the 6 inside the radicals (both copies) or the added constant is fixed at 3.'


def solve(a=6, k=3):
    return 2 * a + k


def check(a=6, k=3):
    import math
    r = math.sqrt(a * a - 3 * math.sqrt(3))
    x = (a + r) ** (1 / 3) + (a - r) ** (1 / 3)
    v = x ** 3 - 3 * math.sqrt(3) * x + k
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
