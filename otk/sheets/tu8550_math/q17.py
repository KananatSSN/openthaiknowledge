"""ข้อ 17 — adjacent midpoints are 2 apart, so the semicircles have radius 1; the centre is √2 from each midpoint, leaving a radius √2 − 1
and area (3 − 2√2)π.

The answer is the coefficient of π. ``check`` finds the tangent radius by bisection."""

PARAMS = {'side2': 8}
ANSWER = 0.1715728752538099
VARIANTS = [{'side2': 18}, {'side2': 2}, {'side2': 32}]
TOL = 1e-9
NOTE = 'The answer (3 − 2√2) ≈ 0.1716 is given as a float.'


def solve(side2=8):
    import math
    s = math.sqrt(side2)
    R = s / (2 * math.sqrt(2))   # adjacent midpoints are s/√2 apart; each radius is half that
    r = s / 2 - R
    return r * r


def check(side2=8):
    import math
    s = math.sqrt(side2)
    E, F = (0.0, s / 2), (s / 2, 0.0)
    lo, hi = 0.0, s
    for _ in range(200):
        m = (lo + hi) / 2
        if math.dist(E, F) > 2 * m:
            lo = m
        else:
            hi = m
    R = lo
    r = s / 2 - R
    return r * r
