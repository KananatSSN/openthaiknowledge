"""ข้อ 14–15 — ทรงตันระหว่าง x = 0, x = a, y = 0, y = b, z = 0 และ x + 2z = c (a = 3, b = 2, c = 4).

The height is z = (c − x)/2, so V = ∫₀^b ∫₀^a (c − x)/2 dx dy = ½∫₀²∫₀³(4 − x) dx dy. The answer is
(height constant, height x-coefficient, x-limit, y-limit) = (2, −1/2, 3, 2). ``check`` finds the top
of the solid by bisection at sample points and fits it linearly.
"""

from otk.sheets._shared.calculus import project

PARAMS = {"a": 3.0, "b": 2.0, "c": 4.0}
ANSWER = (2.0, -0.5, 3.0, 2.0)
VARIANTS = [{"c": 6.0}, {"a": 2.0}, {"b": 1.0, "c": 5.0}]
TOL = 1e-8


def solve(a=3.0, b=2.0, c=4.0):
    return (c / 2, -0.5, a, b)


def check(a=3.0, b=2.0, c=4.0):
    def top(x):
        lo, hi = 0.0, 10 * c
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if x + 2 * mid <= c else (lo, mid)
        return (lo + hi) / 2

    xs = [a * k / 6 for k in range(7)]
    const, slope = project(xs, [top(x) for x in xs], [lambda x: 1.0, lambda x: x])
    return (const, slope, a, b)
