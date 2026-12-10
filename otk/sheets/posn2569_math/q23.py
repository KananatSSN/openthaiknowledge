"""ข้อ 23 — radius r = 3; centres P = (2r/√3, 0) and Q = (L − r/√3, −r) must be 2r apart, giving L = 2√3r and area 3√3r² = 27√3.

The answer is the triangle's area for diameter D. ``check`` bisects on L and tests the third centre."""

PARAMS = {'D': 6}
ANSWER = 46.76537180435969
VARIANTS = [{'D': 4}, {'D': 10}, {'D': 2}]
TOL = 1e-9


def solve(D=6):
    import math
    r = D / 2
    return 3 * math.sqrt(3) * r * r


def check(D=6):
    import math
    r = D / 2
    k = math.sqrt(3)
    P = lambda L: (2 * r / k, 0.0)
    Q = lambda L: (L - r / k, -r)
    lo, hi = 2 * r, 20 * r
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.dist(P(m), Q(m)) < 2 * r else (lo, m)
    L = lo
    Rc = (L / 2 - r / k, -k * L / 2 + r)
    assert abs(math.dist(Rc, P(L)) - 2 * r) < 1e-6 and abs(math.dist(Rc, Q(L)) - 2 * r) < 1e-6
    return k * L * L / 4
