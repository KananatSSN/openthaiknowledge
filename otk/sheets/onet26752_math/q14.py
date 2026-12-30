"""ข้อ 14 — BC = 8 and CD = 8 · 3/6 = 4, so AD = 6.

``check`` finds the point E on BC with coordinates; de is the 3."""
PARAMS = {'de': 3}
ANSWER = 6
TOL = 1e-09
VARIANTS = [{'de': 1.5}]


def solve(de=3):
    return 10 - 8 * de / 6


def check(de=3):
    # A = (0, 0), C = (10, 0); B = (3.6, 4.8)
    low, high = 3.6, 10
    for _ in range(80):
        x = (low + high) / 2
        low, high = (x, high) if 4.8 * (10 - x) / 6.4 > de else (low, x)
    return low

