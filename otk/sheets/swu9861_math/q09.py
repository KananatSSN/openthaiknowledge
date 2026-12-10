"""ข้อ 9 — pages 1–9 use 9 digits, 10–99 use 180 and 100–400 use 903: 1092.

The answer is the digits. ``check`` writes out every page number."""

PARAMS = {'n': 400}
ANSWER = 1092
VARIANTS = [{'n': 99}, {'n': 1000}, {'n': 250}]


def solve(n=400):
    total, d, lo = 0, 1, 1
    while lo <= n:
        hi = min(n, 10 * lo - 1)
        total += (hi - lo + 1) * d
        d += 1
        lo *= 10
    return total


def check(n=400):
    return sum(len(str(p)) for p in range(1, n + 1))
