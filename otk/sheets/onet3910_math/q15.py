"""ข้อ 15 — 22/7 · r = 44 gives r = 14 and 22/7 · 196/2 = 308.

``check`` cuts the half disc into thin triangles; s is the 44."""
PARAMS = {'s': 44}
ANSWER = 308
TOL = 1e-09
VARIANTS = [{'s': 22}]


def solve(s=44):
    r = s * 7 / 22
    return s * r / 2


def check(s=44):
    r = next(k for k in range(1, 100) if 22 * k == 7 * s)
    return round(sum(s / 1000 * r / 2 for _ in range(1000)), 6)

