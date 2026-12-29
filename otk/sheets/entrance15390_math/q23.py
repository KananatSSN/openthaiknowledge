"""ข้อ 23 — the sum is 2/(3 · 2ᵐ), above 0.01 while 2ᵐ < 66.7: m = 6.

``check`` adds many terms for each m."""
PARAMS = {'v': 0.01}
ANSWER = '2'
VARIANTS = [{'v': 0.001}, {'v': 0.1}]


def solve(v=0.01):
    m = 0
    while 2 / (3 * 2 ** (m + 1)) > v:
        m += 1
    return str((m - 1) // 3 + 1)


def check(v=0.01):
    ok = [m for m in range(1, 13) if sum((-1) ** k / 2 ** (m + k) for k in range(60)) > v]
    return next(str(i) for i, s in enumerate(((1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12)), 1) if max(ok) in s)
