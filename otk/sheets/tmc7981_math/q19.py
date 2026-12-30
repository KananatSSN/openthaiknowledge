"""ข้อ 19 — Both numbers must be squares, and there are 44 squares up to 2020: 44² = 1936.

``check`` tests a smaller set pair by pair (√a + √b rational makes √a rational) and scales it with exact squares; N is 2020."""
from math import isqrt

PARAMS = {'N': 2020}
ANSWER = 1936
VARIANTS = [{'N': 1000}]


def solve(N=2020):
    return isqrt(N) ** 2


def check(N=2020):
    # (√a + √b)² = a + b + 2√(ab): rational sum needs ab a square and the whole a square of a rational
    count = 0
    for a in range(1, N + 1):
        for b in range(a, N + 1):
            r = isqrt(a * b)
            if r * r == a * b and isqrt(a + b + 2 * r) ** 2 == a + b + 2 * r:
                count += 1 if a == b else 2
    return count
