"""ข้อ 9 — 3s³ = 24 gives s = 2; three quarters of 22/7 · 2² · 1/2 are 33/7.

``check`` adds up small sectors; v is the 24."""
PARAMS = {'v': 24}
ANSWER = 4.714285714285714
TOL = 1e-09
VARIANTS = [{'v': 81}]


def solve(v=24):
    s = round((v / 3) ** (1 / 3))
    return 3 / 4 * 22 / 7 * s * s / 2


def check(v=24):
    s = next(k for k in range(1, 50) if k * k * 3 * k == v)
    return sum(s * (22 / 7 * 2 * s / 360) / 2 * 0.5 for _ in range(270))

