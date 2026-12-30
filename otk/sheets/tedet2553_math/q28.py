"""ข้อ 28 — The 20 multiples 12, 18, …, 156.

``check`` looks for two factors of each multiple of 6; m is the 13."""
PARAMS = {'m': 13}
ANSWER = 20
VARIANTS = [{'m': 10}]


def solve(m=13):
    return len({a * b for a in range(3, m + 1) for b in range(a, m + 1) if a * b % 6 == 0})


def check(m=13):
    return sum(any(k % a == 0 and 3 <= k // a <= m for a in range(3, m + 1)) for k in range(6, m * m + 1, 6))

