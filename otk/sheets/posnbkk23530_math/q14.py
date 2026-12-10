"""ข้อ 14 — with radius R and the lower circle centred at the origin, the apex is (0, 3R) and the sides meet the lower circle at
sin φ = 1/3; the side is R/3 from the upper centre, so the small circle has radius (R − R/3)/2 = R/3 and the area ratio is 1/9.

The answer is the ratio for a lower radius ρR (the paper has ρ = 1). ``check`` finds the chord and fits the small circle by bisection."""

PARAMS = {'rho': 1.0}
ANSWER = 0.1111111111111111
VARIANTS = [{'rho': 0.5}, {'rho': 2.0}, {'rho': 1.5}]
TOL = 1e-9


def solve(rho=1.0):
    s = rho / (rho + 2)
    return ((1 - s) / 2) ** 2


def check(rho=1.0):
    import math
    R = 1.0
    r1 = rho * R
    Ou = (0.0, r1 + R)
    apex = (0.0, r1 + 2 * R)
    # right side: line through apex tangent to the lower circle; direction (sin φ, -cos φ)
    lo, hi = 0.0, math.pi / 2
    def d_lower(ph):
        n = (math.cos(ph), math.sin(ph))           # unit normal of the line through apex with direction (sin ph, -cos ph)
        return abs(n[0] * (0 - apex[0]) + n[1] * (0 - apex[1]))
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if d_lower(m) < r1 else (lo, m)
    n = (math.cos(lo), math.sin(lo))
    du = abs(n[0] * (Ou[0] - apex[0]) + n[1] * (Ou[1] - apex[1]))
    # small circle: centre on the normal through the chord's midpoint, away from Ou, touching the chord and the big circle
    a, b = 0.0, R
    for _ in range(200):
        r = (a + b) / 2
        a, b = (r, b) if du + 2 * r < R else (a, r)
    return (a / R) ** 2
