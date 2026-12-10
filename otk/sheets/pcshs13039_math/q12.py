"""ข้อ 1.12 — power of a point: TA² = TB·TC = TB(TB + 9) = 36, so TB = 3.

The answer is TB. ``check`` builds the circle and the secant in coordinates."""

PARAMS = {'at': 6, 'bc': 9}
ANSWER = 3.0
VARIANTS = [{'at': 10, 'bc': 21}, {'bc': 5}, {'at': 4, 'bc': 6}]
TOL = 1e-3


def solve(at=6, bc=9):
    import math
    return (-bc + math.sqrt(bc * bc + 4 * at * at)) / 2


def check(at=6, bc=9):
    import math
    R = 5.0 + bc
    T = (R, float(at))                              # tangent at A = (R, 0) is the line x = R
    def chord(phi):
        d = (math.cos(phi), math.sin(phi))         # ray from T into the circle
        b = T[0] * d[0] + T[1] * d[1]
        disc = b * b - (T[0] ** 2 + T[1] ** 2 - R * R)
        return (-b - math.sqrt(disc), -b + math.sqrt(disc)) if disc >= 0 else (None, None)
    best = None
    for i in range(1, 200000):
        phi = math.pi + math.atan2(-T[1], -T[0]) * 0 + i * math.pi / 200000 - math.pi / 2
        t1, t2 = chord(phi)
        if t1 is not None and t1 > 0:
            if best is None or abs((t2 - t1) - bc) < abs(best[1] - bc):
                best = (t1, t2 - t1)
    return best[0]
