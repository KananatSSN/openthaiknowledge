"""ข้อ 24 — the domain is −½ ≤ x ≤ 4 without x = 1, so the whole numbers are 0, 2, 3, 4 and the squares add to 29.

The roots are √(m − x) and √(kx + 1). ``check`` tries to evaluate y at each whole number."""
import math

PARAMS = {'m': 4, 'k': 2}
ANSWER = 29
VARIANTS = [{'m': 7}, {'k': 3, 'm': 5}, {'m': 10, 'k': 1}]


def solve(m, k):
    # kx + 1 = m − x at x = (m − 1)/(k + 1); for k ≥ 1 the only whole x < 0 allowed is −1, when k = 1
    first = -1 if k == 1 else 0
    return sum({x * x for x in range(first, m + 1) if x * (k + 1) != m - 1})


def check(m, k):
    squares = set()
    for x in range(-50, 51):
        try:
            (x * x + 2) / (math.sqrt(m - x) - math.sqrt(k * x + 1))
        except (ValueError, ZeroDivisionError):
            continue
        squares.add(x * x)
    return sum(squares)
