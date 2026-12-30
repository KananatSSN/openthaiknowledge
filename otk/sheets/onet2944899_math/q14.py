"""ข้อ 14 — 2p + 7 ≤ 38, so p ≤ 15.5: at most 15.

``check`` tries the numbers; m is the 19."""
PARAMS = {'m': 19}
ANSWER = 15
VARIANTS = [{'m': 22}]


def solve(m=19):
    return (2 * m - 7) // 2


def check(m=19):
    return max(p for p in range(100) if (p + p + 7) / 2 <= m)

