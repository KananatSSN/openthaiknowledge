"""ข้อ 13 — sliding one diagonal along the bases makes a right triangle with legs 5 and d and height 4 to the hypotenuse: 5d/√(25 + d²) = 4
gives d = 20/3 and the area 5·(20/3)/2 = 50/3.

The answer is the area for height h and diagonal d₁. ``check`` builds the trapezoid in coordinates."""

PARAMS = {'h': 4, 'd1': 5}
ANSWER = 16.666666666666668
VARIANTS = [{'d1': 6}, {'h': 3}, {'h': 12, 'd1': 13}]
TOL = 1e-9


def solve(h=4, d1=5):
    import math
    d2 = h * d1 / math.sqrt(d1 * d1 - h * h)
    return d1 * d2 / 2


def check(h=4, d1=5):
    import math
    # bases on y = 0 and y = h; diagonal 1 from (0, 0) to (u, h) with u = sqrt(d1^2 - h^2); diagonal 2 perpendicular
    u = math.sqrt(d1 * d1 - h * h)
    # diagonal 2 from (p, 0) to (q, h), perpendicular: (q - p) u + h * h = 0
    w = -h * h / u                          # q - p
    p = (u - w) / 2
    P = [(0.0, 0.0), (p, 0.0), (u, h), (p + w, h)]
    # area of the trapezoid with bases [0, p] at y = 0 and [p + w, u] at y = h
    v = (p + abs(u - (p + w))) * h / 2
    assert abs((P[2][0] - P[0][0]) * (P[3][0] - P[1][0]) + h * h) < 1e-9
    return v
