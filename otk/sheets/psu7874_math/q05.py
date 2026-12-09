"""ข้อ 5 — foci (−3, 2), (5, 2) and the point (6, 2) give 2a = 10, so the ellipse has centre (1, 2), a = 5, c = 4, b = 3; at x = 1,
y = −1 or 5, product −5.

The answer is the product of the y. ``check`` bisects the distance sum along x = at."""

PARAMS = {'f1': (-3, 2), 'f2': (5, 2), 'p': (6, 2), 'at': 1}
ANSWER = -5
VARIANTS = [{'p': (7, 2)}, {'at': 3}, {'f1': (-1, 2), 'p': (8, 2)}]


def solve(f1=(-3, 2), f2=(5, 2), p=(6, 2), at=1):
    import math
    s = math.dist(f1, f2 if False else p) + math.dist(f2, p)
    cx, cy = (f1[0] + f2[0]) / 2, f1[1]
    a, c = s / 2, abs(f2[0] - f1[0]) / 2
    b2 = a * a - c * c
    dy = math.sqrt(b2 * (1 - (at - cx) ** 2 / (a * a)))
    v = (cy - dy) * (cy + dy)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v


def check(f1=(-3, 2), f2=(5, 2), p=(6, 2), at=1):
    import math
    s = math.dist(f1, p) + math.dist(f2, p)
    g = lambda y: math.dist((at, y), f1) + math.dist((at, y), f2) - s
    ys = []
    for lo, hi in ((f1[1], f1[1] + 100.0), (f1[1] - 100.0, f1[1])):
        for _ in range(200):
            m = (lo + hi) / 2
            if (g(m) > 0) == (g(hi) > 0):
                hi = m
            else:
                lo = m
        ys.append((lo + hi) / 2)
    v = ys[0] * ys[1]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
