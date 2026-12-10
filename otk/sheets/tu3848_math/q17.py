"""ข้อ 17 — opposite sides parallel: 15u + 6v + 12w − 10u − 9v − 8w = 0, i.e. 5u − 3v + 4w = 0, so the side directions make a 3-4-5
triangle (cos ∠(u, v) = 0.6); walking the sides and using the shoelace formula gives 222.

The answer is the area. CA ∥ FA is read as CD ∥ FA. ``check`` finds the direction angle by bisection on |w| = 1."""

PARAMS = {'sides': (15, 6, 12, 10, 9, 8)}
ANSWER = 222.0
VARIANTS = [{'sides': (16, 6, 12, 10, 9, 8)}, {'sides': (15, 7, 12, 10, 9, 8)}, {'sides': (14, 6, 13, 10, 9, 9)}]
TOL = 1e-6
NOTE = "The printed 'CA ∥ FA' is read as CD ∥ FA (opposite sides)."


def solve(sides=(15, 6, 12, 10, 9, 8)):
    import math
    ab, bc, cd, de, ef, fa = sides
    su, sv, sw = ab - de, bc - ef, cd - fa
    cs = (sw * sw - su * su - sv * sv) / (2 * su * sv)
    t = math.acos(cs)
    u = (1.0, 0.0)
    v = (math.cos(t), math.sin(t))
    w = (-(su * u[0] + sv * v[0]) / sw, -(su * u[1] + sv * v[1]) / sw)
    P = [(0.0, 0.0)]
    for L, d in zip(sides, (u, v, w, (-u[0], -u[1]), (-v[0], -v[1]), (-w[0], -w[1]))):
        P.append((P[-1][0] + L * d[0], P[-1][1] + L * d[1]))
    P = P[:6]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2


def check(sides=(15, 6, 12, 10, 9, 8)):
    import math
    ab, bc, cd, de, ef, fa = sides
    su, sv, sw = ab - de, bc - ef, cd - fa
    def wlen(t):
        return math.hypot(su + sv * math.cos(t), sv * math.sin(t)) / abs(sw) - 1
    lo, hi = 1e-9, math.pi - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        if (wlen(lo) > 0) == (wlen(mid) > 0):
            lo = mid
        else:
            hi = mid
    t = lo
    dirs = [(1.0, 0.0), (math.cos(t), math.sin(t))]
    dirs.append((-(su + sv * math.cos(t)) / sw, -(sv * math.sin(t)) / sw))
    dirs += [(-x, -y) for x, y in dirs]
    x = y = area2 = 0.0
    for L, (dx, dy) in zip(sides, dirs):
        nx, ny = x + L * dx, y + L * dy
        area2 += x * ny - nx * y
        x, y = nx, ny
    return abs(area2) / 2
