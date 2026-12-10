"""ข้อ 5 — 2y³ − 5y² − 6y + 9 = (y − 3)(y − 1)(2y + 3); P(x) = (x + 3)² − 1 ≥ −1 rules out y = −3/2, and P(x) = 1, 3 give root products
9 − 2 = 7 and 9 − 4 = 5: 35.

The answer is the product of the real x for P(x) = (x + h)² − d and outer roots R. ``check`` takes real roots of the degree-6
composition with numpy."""

PARAMS = {'h': 3, 'd': 1, 'R': (3, 1, -1.5)}
ANSWER = 35
VARIANTS = [{'R': (3, 2, -1.5)}, {'h': 2, 'd': 4}, {'h': 1, 'd': 3, 'R': (5, 1, -2)}]
TOL = 1e-6
NOTE = 'The outer cubic is 2(y − 3)(y − 1)(y + 3/2); variants give its roots.'


def solve(h=3, d=1, R=(3, 1, -1.5)):
    prod = 1
    for r in R:
        if d + r > 0:
            prod *= h * h - (d + r)
        elif d + r == 0:
            prod *= -h
    v = prod
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(h=3, d=1, R=(3, 1, -1.5)):
    import numpy as np
    Px = np.poly1d([1, 2 * h, h * h - d])
    outer = np.poly1d(np.poly(R))
    comp = outer(Px)
    rs = []
    for r in comp.roots:
        if abs(r.imag) < 1e-6 and all(abs(r.real - s) > 1e-5 for s in rs):
            rs.append(r.real)
    v = float(np.prod(rs))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
