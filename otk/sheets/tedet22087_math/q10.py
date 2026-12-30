"""ข้อ 10 — 168 and 172.

``check`` rounds every number; m is the last number."""
PARAMS = {'m': 176}
ANSWER = 2
VARIANTS = [{'m': 171}]


def solve(m=176):
    return sum(k % 4 == 0 and 165 <= k < 175 for k in range(161, m + 1))


def check(m=176):
    return len([k for k in range(4, m + 1, 4) if k > 160 and (k + 5) // 10 * 10 == 170])

