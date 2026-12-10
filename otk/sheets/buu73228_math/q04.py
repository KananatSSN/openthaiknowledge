"""ข้อ 2.2 — y = x/2 − 1 for x ≤ 2 and −√(x − 2) for x > 2: the line meets the y-axis at −1 and reaches (2, 0), where the falling root
branch starts, so the graph is continuous with a corner at (2, 0) and passes (6, −2).

A sketch; recorded as (y-intercept, value at x = a from the left, from the right, y at x = a + 4) for y = mx + c (x ≤ a), −√(x − a)
(x > a). ``check`` evaluates near the joint."""

PARAMS = {'m': 0.5, 'c': -1.0, 'a': 2.0}
ANSWER = (-1.0, 0.0, 0.0, -2.0)
VARIANTS = [{'c': 1.0}, {'m': -1.0}, {'a': 4.0}]
TOL = 1e-6
NOTE = 'A sketch, with no printed answer; recorded as the key features that fix it.'


def solve(m=0.5, c=-1.0, a=2.0):
    return (c, m * a + c, 0.0, -2.0)


def check(m=0.5, c=-1.0, a=2.0):
    import math
    f = lambda x: m * x + c if x <= a else -math.sqrt(x - a)
    r = lambda v: round(v, 6) + 0.0
    return (f(0.0) if a >= 0 else None, r(f(a)), r(f(a + 1e-14)), f(a + 4))
