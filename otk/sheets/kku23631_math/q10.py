"""ข้อ 10 — y² = 4x − x³ needs x(4 − x²) ≥ 0: x ≤ −2 or 0 ≤ x ≤ 2. The integers of [−5, 5] in the domain are −5, −4, −3, −2, 0, 1, 2:
seven.

The answer is the count. ``solve`` counts the domain's pieces; ``check`` tests each integer."""

PARAMS = {'a': 4, 'n': 5}
ANSWER = 7
VARIANTS = [{'a': 9}, {'n': 8}, {'a': 1, 'n': 3}]


def solve(a=4, n=5):
    import math
    r = math.isqrt(a)
    left = max(0, n - r + 1) if r * r == a else max(0, n - math.isqrt(a))
    return left + min(r, n) + 1


def check(a=4, n=5):
    return sum(1 for x in range(-n, n + 1) if a * x - x ** 3 >= 0)
