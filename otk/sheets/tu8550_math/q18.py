"""ข้อ 18 — n consecutive integers have variance (n² − 1)/12 = 10, so n = 11; with median 30 they run 25 to 35: the largest is 35.

The answer is the largest. ``check`` tries runs."""

PARAMS = {'var': 10, 'median': 30}
ANSWER = 35
VARIANTS = [{'var': 2}, {'median': 50}, {'var': 30, 'median': 100}]


def solve(var=10, median=30):
    import math
    n = math.isqrt(12 * var + 1)
    assert n * n == 12 * var + 1 and n % 2 == 1
    return median + (n - 1) // 2


def check(var=10, median=30):
    for n in range(1, 200, 2):
        xs = list(range(median - n // 2, median + n // 2 + 1))
        m = sum(xs) / n
        if abs(sum((x - m) ** 2 for x in xs) / n - var) < 1e-9:
            return xs[-1]
    return None
