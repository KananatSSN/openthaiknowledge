"""ข้อ 22 — AB = AE with ∠BAE = 110° gives x = 35°; CD = DE with ∠DCE = 25° gives ∠DEC = 25° and y = 130°: y − x = 95.

The answer is y − x. ``check`` builds each isosceles triangle and measures."""

PARAMS = {'bae': 110.0, 'dce': 25.0}
ANSWER = 95.0
VARIANTS = [{'bae': 100.0}, {'dce': 40.0}, {'bae': 60.0, 'dce': 30.0}]
TOL = 1e-6


def solve(bae=110.0, dce=25.0):
    return (180 - 2 * dce) - (180 - bae) / 2


def check(bae=110.0, dce=25.0):
    import math

    def base_angle(apex):
        A = (0.0, 0.0)
        B = (1.0, 0.0)
        E = (math.cos(math.radians(apex)), math.sin(math.radians(apex)))
        u, v = (A[0] - B[0], A[1] - B[1]), (E[0] - B[0], E[1] - B[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

    x = base_angle(bae)
    lo, hi = 0.0, 180.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if base_angle(m) > dce else (lo, m)
    return lo - x
