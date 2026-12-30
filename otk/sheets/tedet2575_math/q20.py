"""ข้อ 20 — 403 + 80 + 16 + 3.

``check`` counts the factors 5 in every number; n is the 2016."""
PARAMS = {'n': 2016}
ANSWER = 502
VARIANTS = [{'n': 1000}]


def solve(n=2016):
    return n // 5 + n // 25 + n // 125 + n // 625


def check(n=2016):
    total = 0
    for k in range(1, n + 1):
        while k % 5 == 0:
            k //= 5
            total += 1
    return total

