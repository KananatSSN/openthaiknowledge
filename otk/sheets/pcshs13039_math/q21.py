"""ข้อ 2.6 — f(n) = √(n + 1) − √n, so x = √2560 − 1 and 1/x = (√2560 + 1)/2559: a + b = 5119.

The answer is a + b. ``N`` is the last term. ``check`` adds the terms numerically and searches b."""

PARAMS = {'N': 2559}
ANSWER = 5119
VARIANTS = [{'N': 200}, {'N': 500}, {'N': 1000}]


def solve(N=2559):
    return (N + 1) + N


def check(N=2559):
    import math
    x = sum(1 / (math.sqrt(n) + math.sqrt(n + 1)) for n in range(1, N + 1))
    for b in range(1, 4 * N):
        a = (b / x - 1) ** 2
        if abs(a - round(a)) < 1e-7 and round(a) > 0:
            return round(a) + b
    return None
