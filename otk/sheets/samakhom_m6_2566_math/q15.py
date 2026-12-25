"""ข้อ 15 — 2025 = 45² = 27² + 36² is the only way: 63.

``n`` is the 2025. ``solve`` looks for squares; ``check`` tries all pairs."""
import math

PARAMS = {'n': 2025}
ANSWER = 63
VARIANTS = [{'n': 625}, {'n': 1105}, {'n': 50}]


def solve(n):
    return max(x + math.isqrt(n - x * x) for x in range(1, math.isqrt(n - 1) + 1) if math.isqrt(n - x * x) ** 2 == n - x * x)


def check(n):
    return max(x + y for x in range(1, 60) for y in range(1, 60) if x * x + y * y == n)
