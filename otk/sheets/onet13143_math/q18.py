"""ข้อ 18 — 40x + 3000 ≤ 12000 gives x ≤ 225.

``check`` tries the areas; m is the 12000."""
PARAMS = {'m': 12000}
ANSWER = 225
VARIANTS = [{'m': 10000}]


def solve(m=12000):
    return (m - 3000) // 40


def check(m=12000):
    return max(x for x in range(1000) if 40 * x + 3000 <= m)

