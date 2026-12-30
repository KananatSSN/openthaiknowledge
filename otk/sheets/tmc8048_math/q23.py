"""ข้อ 23 — The slopes are −2a and 1/(4√a); their product −√a/2 is −1 for a = 4.

``check`` uses the normal vectors (2a, 1) and (1, −4√a); m is the 4."""
PARAMS = {'m': 4}
ANSWER = 4
VARIANTS = [{'m': 2}]


def solve(m=4):
    return m * m / 4


def check(m=4):
    lo, hi = 0.1, 100.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 2 * a * 1 - m * a ** 0.5 < 0 else (lo, a)
    return round(lo, 9)
