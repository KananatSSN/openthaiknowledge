"""ข้อ 21 — m(m − 1) = 6 − n²: n = 0 gives m = 3, −2 and n = ±2 gives m = 2, −1: 2 + 4 = 6 pairs.

``check`` searches a square of points; k is the 6."""
PARAMS = {'k': 6}
ANSWER = 6
VARIANTS = [{'k': 3}]


def solve(k=6):
    total = 0
    for n in range(-k, k + 1):
        rest = k - n * n
        if rest >= 0:
            m = 0
            while m * (m + 1) < rest:
                m += 1
            total += 2 * (m * (m + 1) == rest)
    return total


def check(k=6):
    return sum(m * m - m + n * n == k for m in range(-50, 51) for n in range(-50, 51))
