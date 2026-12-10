"""ข้อ 25 — the six unit circles through the centre leave the shaded parts covered by exactly one or exactly three of them; at radius ρ
each circle covers angles within arccos(ρ/2) of its centre's direction, and integrating the 1- and 3-fold arcs out to √3 gives
3π − 3√3.

The answer is the shaded area. The shading rule is read from the figure. ``solve`` integrates the exact angular measure over ρ;
``check`` counts coverage on a grid."""

PARAMS = {'k': 6, 'shade': (1, 3)}
ANSWER = 4.228600154014119
VARIANTS = [{'shade': (2,)}, {'shade': (1,)}, {'shade': (3,)}]
TOL = 5e-3
NOTE = "Shaded = covered by exactly one or exactly three small circles, read from the page's figure; 3π − 3√3 ≈ 4.2286."


def solve(k=6, shade=(1, 3)):
    import math
    R = math.sqrt(3)
    def arc(rho):
        alpha = math.degrees(math.acos(min(1.0, rho / 2)))
        span, step = 2 * alpha, 360 / k
        q = int(span // step)
        rem = span - q * step
        meas = {q + 1: rem * k, q: (step - rem) * k}
        return sum(m for c, m in meas.items() if c in shade) * math.pi / 180
    N = 20000
    h = R / N
    tot = 0.0
    for i in range(N):
        rho = (i + 0.5) * h
        tot += arc(rho) * rho * h
    return tot


def check(k=6, shade=(1, 3)):
    import math
    R = math.sqrt(3)
    cs = [(math.cos(2 * math.pi * j / k), math.sin(2 * math.pi * j / k)) for j in range(k)]
    N = 1400
    h = 2 * R / N
    tot = 0
    for i in range(N):
        x = -R + (i + 0.5) * h
        for j in range(N):
            y = -R + (j + 0.5) * h
            if x * x + y * y > 3:
                continue
            c = sum(1 for a, b in cs if (x - a) ** 2 + (y - b) ** 2 < 1)
            tot += c in shade
    return tot * h * h
