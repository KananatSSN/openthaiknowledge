"""ข้อ 22 — 5 is (y − 2)²/16 − (x + 1)²/9 = 1 with c = 5: the foci are (−1, 7) and (−1, −3), not (−1, 6).

``check`` takes points of the curves and measures the distances to the foci."""
from math import hypot, sqrt

PARAMS = {'top': 6}                             # F₁(−1, top) in statement 5
ANSWER = '5'
VARIANTS = [{'top': 7}]


def solve(top=6):
    return 'ไม่มี' if top == 7 else '5'


def check(top=6):
    def ys(a, b, c, d, e, x):                   # ax² + by² + cx + dy + e = 0
        q = a * x * x + c * x + e
        r = d * d - 4 * b * q
        return [(-d + s * sqrt(r)) / (2 * b) for s in (1, -1)] if r >= 0 else []

    def focal(k, f, g, s):
        P = [(x, y) for x in (j / 4 for j in range(-80, 81)) for y in ys(*k, x)]
        v = [abs(hypot(x - f[0], y - f[1]) + s * hypot(x - g[0], y - g[1])) for x, y in P]
        return max(v) - min(v) < 1e-6
    w = ys(4, 4, 20, 12, 9, 0)                  # it touches the Y axis
    one = len(w) == 2 and abs(w[0] - w[1]) < 1e-9 and (-20 / 8, -12 / 8) == (-5 / 2, -3 / 2)
    t = (one, focal((25, 169, 150, 0, -4000), (9, 0), (-15, 0), 1), focal((25, 9, 50, -36, -164), (-1, 6), (-1, -2), 1),
         focal((25, -144, 150, 0, -3375), (10, 0), (-16, 0), -1), focal((16, -9, 32, 36, 124), (-1, top), (-1, -3), -1))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
