"""ข้อ 19 — 0 < 2n − 10 ≤ 6 gives n = 6, 7, 8, so 5 is impossible.

``check`` tries the options; d is the 6."""
PARAMS = {'d': 6}
ANSWER = 5
VARIANTS = [{'d': 4}]


def solve(d=6):
    bad = tuple(n for n in (5, 6, 7, 8) if not 5 < n <= 5 + d / 2)
    return bad[0] if len(bad) == 1 else bad


def check(d=6):
    good = {n for n in range(100) if 10 < 2 * n and 2 * n - 10 <= d}
    bad = tuple(sorted({5, 6, 7, 8} - good))
    return bad[0] if len(bad) == 1 else bad

