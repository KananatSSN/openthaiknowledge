"""ข้อ 6.1 — f = x/(1 − x²): vertical asymptotes x = ±1 where the denominator vanishes and the numerator does not; deg 1 < deg 2, so
y = 0.

The answer is ((vertical asymptotes), horizontal asymptote) for x/(a − x²). ``check`` finds sign changes and evaluates far out."""

PARAMS = {'a': 1.0}
ANSWER = ((-1.0, 1.0), 0.0)
VARIANTS = [{'a': 4.0}, {'a': 9.0}, {'a': 2.25}]
TOL = 1e-9


def solve(a=1.0):
    import math
    r = math.sqrt(a)
    return ((-r, r), 0.0)


def check(a=1.0):
    d = lambda x: a - x * x
    roots = []
    grid = [i / 1000 for i in range(-20000, 20001)]
    for u, w in zip(grid, grid[1:]):
        if d(u) == 0:
            roots.append(u)
        elif d(u) * d(w) < 0:
            lo, hi = u, w
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if d(lo) * d(m) > 0 else (lo, m)
            roots.append(round(lo, 9))
    far = 1e9 / (a - 1e18)
    return (tuple(roots), round(far, 6) + 0.0)
