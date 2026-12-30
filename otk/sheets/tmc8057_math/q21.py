"""ข้อ 21 — 1/a = b and −b/a = a give a³ = −1, so a = b = −1 and the sum is −2.

``check`` bisects a along b = 1/a; s is the sign in f⁻¹(x) = bx + s·a."""
PARAMS = {'s': 1}
ANSWER = -2
VARIANTS = [{'s': -1}]


def solve(s=1):
    return -2 * s


def check(s=1):
    # f(f⁻¹(0)) = 0: a · s·a + b = 0 with b = 1/a
    lo, hi = (-5.0, -1e-6) if s > 0 else (1e-6, 5.0)

    def g(a):
        return s * a * a + 1 / a
    up = g(hi) > g(lo)
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (lo, a) if (g(a) > 0) == up else (a, hi)
    assert abs(g(lo)) < 1e-9
    return round(lo + 1 / lo, 9)
