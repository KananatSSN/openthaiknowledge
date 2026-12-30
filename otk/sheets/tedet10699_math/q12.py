"""ข้อ 12 — 7, then 14, 22, 38, 70, 134 and 262.

``check`` uses the closed form 2ᵏ·4 + 6; m is the 200."""
PARAMS = {'m': 200}
ANSWER = 262
VARIANTS = [{'m': 300}]


def solve(m=200):
    n = 0 + 10
    while True:
        n = (n - 3) * 2
        if n > m:
            return n


def check(m=200):
    # n − 6 doubles every time, starting with 10 − 6 = 4
    return next(4 * 2 ** k + 6 for k in range(1, 100) if 4 * 2 ** k + 6 > m)

