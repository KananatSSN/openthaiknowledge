"""ข้อ 39 — unfolding the 45° wedge across three mirrors sends A to the far end of a diameter, so ∠APA* = 90° and the straight
path PA* has length 7: (2R)² = 1² + 7², R = 5/√2.

The answer is R. ``check`` traces the ray through its reflections and bisects R."""

PARAMS = {'ap': 1.0, 'L': 7.0}
ANSWER = 5 / 2 ** 0.5
VARIANTS = [{'ap': 2.0}, {'L': 5.0}, {'ap': 3.0, 'L': 9.0}]
TOL = 1e-6


def solve(ap=1.0, L=7.0):
    return (ap * ap + L * L) ** 0.5 / 2


def check(ap=1.0, L=7.0):
    import math

    def path(R):
        A = (R * math.cos(math.radians(45)), R * math.sin(math.radians(45)))
        th = math.radians(45) - 2 * math.asin(ap / (2 * R))
        P = (R * math.cos(th), R * math.sin(th))
        v = (A[0] - P[0], A[1] - P[1])
        d = (-v[1], v[0])                              # perpendicular to AP, towards OB
        L = math.hypot(*d)
        d = (d[0] / L, d[1] / L)
        mirrors = [(1.0, 0.0), (math.cos(math.radians(45)), math.sin(math.radians(45)))]
        pos, total, nxt = P, 0.0, 0
        for _ in range(3):
            m = mirrors[nxt]
            den = d[0] * m[1] - d[1] * m[0]
            t = (pos[1] * m[0] - pos[0] * m[1]) / den   # pos + t d on the line through O along m
            pos = (pos[0] + t * d[0], pos[1] + t * d[1])
            total += t
            k = d[0] * m[0] + d[1] * m[1]
            d = (2 * k * m[0] - d[0], 2 * k * m[1] - d[1])
            nxt = 1 - nxt
        assert abs((A[0] - pos[0]) * d[1] - (A[1] - pos[1]) * d[0]) < 1e-6
        return total + math.dist(pos, A)

    lo, hi = ap, 1000.0
    for _ in range(200):
        R = (lo + hi) / 2
        lo, hi = (R, hi) if path(R) < L else (lo, R)
    return lo
