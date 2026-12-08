"""ข้อ 3 — สมการแม่นตรง dy/dx = (p y² − a x + b)/(q y − 2p x y − c) (p = 2, a = 4, b = 5, q = 2, c = 4).

Written as (p y² − a x + b) dx + (2p x y − q y + c) dy = 0 it is exact (both cross
derivatives are 2p y). A potential is F = p x y² − (a/2) x² + b x − (q/2) y² + c y, so the
answer is the coefficient tuple of (xy², x², x, y², y): (2, −2, 5, −1, 4), i.e.
2xy² − 2x² + 5x − y² + 4y = C.

``check`` computes F by a line integral from the origin at sample points and fits it
to the five monomials.
"""

from otk.sheets._shared.calculus import potential, project

PARAMS = {"p": 2.0, "a": 4.0, "b": 5.0, "q": 2.0, "c": 4.0}
ANSWER = (2.0, -2.0, 5.0, -1.0, 4.0)
VARIANTS = [{"p": 1.0}, {"a": 6.0, "b": -1.0}, {"q": 3.0, "c": 1.0, "p": 3.0}]
TOL = 1e-8

BASIS = [lambda x, y: x * y * y, lambda x, y: x * x, lambda x, y: x, lambda x, y: y * y, lambda x, y: y]
POINTS = [(0.3 * i - 0.6, 0.25 * j - 0.5) for i in range(5) for j in range(5)]


def solve(p=2.0, a=4.0, b=5.0, q=2.0, c=4.0):
    return (p, -a / 2, b, -q / 2, c)


def check(p=2.0, a=4.0, b=5.0, q=2.0, c=4.0):
    def m(x, y):
        return p * y * y - a * x + b

    def n(x, y):
        return -(q * y - 2 * p * x * y - c)

    values = [potential(m, n, x, y) for x, y in POINTS]
    return project(range(len(POINTS)), values, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
