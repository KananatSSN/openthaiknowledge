"""ข้อ 25 — (2ˣ − 5)² + (3ʸ − 5)² = 0, so both powers are 5: (125 + 125 + 50)/50 = 6.

``check`` finds the smallest value of the left side minus the right side by a search; m is the 10 and 2(m/2)² the 50."""
PARAMS = {'m': 10}
ANSWER = 6
TOL = 1e-4
VARIANTS = [{'m': 4}]


def solve(m=10):
    a, c = m / 2, m * m / 2
    return (2 * a ** 3 + c) / (2 * a * a)


def check(m=10):
    c = m * m / 2

    def gap(u):                                                 # u² − mu + c/2 is one half of the equation
        return u * u - m * u + c / 2
    lo, hi = 0.0, 4.0 * m
    for _ in range(300):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if gap(p) < gap(q) else (p, hi)
    u = (lo + hi) / 2
    assert abs(gap(u)) < 1e-9                                   # the least value is 0, so this is the only solution
    return (2 * u ** 3 + c) / (2 * u * u)

