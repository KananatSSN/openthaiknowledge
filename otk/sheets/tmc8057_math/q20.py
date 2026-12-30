"""ข้อ 20 — The foci are (2, 4) and (2, −2); (y − 1)² = 4p(x + 1) gives 9 = 12p and the distance 2p = 3/2.

``check`` finds the focus of the parabola by the definition; h is the first coordinate of the vertex."""
from math import hypot, sqrt

PARAMS = {'h': -1}
ANSWER = 3 / 2
VARIANTS = [{'h': -7}]


def solve(h=-1):
    # 5(y − 1)² − 4(x − 2)² = 20 has c = 3
    return 9 / (2 * (2 - h))


def check(h=-1):
    c = sqrt(20 / 5 + 20 / 4)
    lo, hi = 0.0, 50.0                                   # p: focus (h + p, 1), directrix x = h − p
    for _ in range(200):
        p = (lo + hi) / 2
        lo, hi = (p, hi) if hypot(2 - h - p, c) > 2 - h + p else (lo, p)
    return 2 * lo
