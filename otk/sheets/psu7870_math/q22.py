"""ข้อ 22 — with side s, BC is s√3/2 above AD and P is h above AD: sh = 23 and ½s(s√3/2 − h) = 20, so s²√3/2 = 63 and the
hexagon, (3√3/2)s², is 189.

The answer is the hexagon's area. ``solve`` uses 3(ADP + 2·BCP); ``check`` bisects s in coordinates."""

PARAMS = {'bcp': 20, 'adp': 23}
ANSWER = 189.0
VARIANTS = [{'bcp': 10}, {'adp': 40}, {'bcp': 5, 'adp': 5}]
TOL = 1e-6


def solve(bcp=20, adp=23):
    return float(3 * (adp + 2 * bcp))


def check(bcp=20, adp=23):
    import math
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    lo, hi = 1e-6, 1000.0
    for _ in range(300):
        s = (lo + hi) / 2
        H = s * math.sqrt(3) / 2
        P = (0.0, adp / s)
        lo, hi = (s, hi) if area((-s / 2, H), (s / 2, H), P) * (1 if P[1] < H else -1) < bcp else (lo, s)
    s = lo
    hexa = [(s * math.cos(k * math.pi / 3), s * math.sin(k * math.pi / 3)) for k in range(6)]
    return abs(sum(hexa[i][0] * hexa[(i + 1) % 6][1] - hexa[(i + 1) % 6][0] * hexa[i][1] for i in range(6))) / 2
