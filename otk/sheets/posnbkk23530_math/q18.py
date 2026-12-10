"""ข้อ 18 — circles on a line touching each other have tangent points 2√(r₁r₂) apart: 2√(4r) + 2r + 2√r = 2√4, so r + 3√r − 2 = 0,
√r = (√17 − 3)/2 and r = (13 − 3√17)/2.

The answer is r for radii a (A) and b (B). ``check`` places the circles and bisects on the gap."""

PARAMS = {'a': 4.0, 'b': 1.0}
ANSWER = 0.3153415615735092
VARIANTS = [{'a': 9.0}, {'b': 4.0, 'a': 16.0}, {'a': 2.0}]
TOL = 1e-9


def solve(a=4.0, b=1.0):
    import math
    # 2r + 2√r(√a + √b) - 2√(ab) = 0
    sa, sb = math.sqrt(a), math.sqrt(b)
    u = (-(sa + sb) + math.sqrt((sa + sb) ** 2 + 4 * sa * sb)) / 2
    return u * u


def check(a=4.0, b=1.0):
    import math
    xa, xb = 0.0, 2 * math.sqrt(a * b)
    def gap(r):
        x1 = xa + 2 * math.sqrt(a * r)
        x2 = xb - 2 * math.sqrt(b * r)
        return (x2 - x1) - 2 * r
    lo, hi = 1e-12, min(a, b)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(m) > 0 else (lo, m)
    return lo
