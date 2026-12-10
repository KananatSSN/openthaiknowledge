"""ข้อ 26 — circles of radius 4, 6, …, 14 touching inside at one point; shaded: the disc of radius 4 and the rings 6–8 and 10–12: (16 + 28 + 44)/196
= 22/49, so b − a = 27.

The answer is b − a. ``check`` integrates the shaded regions numerically (Monte Carlo free: counting grid points).
"""

from fractions import Fraction

PARAMS = {"r0": 4, "step": 2, "n": 6}
ANSWER = 27
VARIANTS = [{"r0": 2}, {"step": 1}, {"n": 4}]


def solve(r0=4, step=2, n=6):
    radii = [r0 + step * k for k in range(n)]
    shaded = radii[0] ** 2 + sum(radii[k + 1] ** 2 - radii[k] ** 2 for k in range(1, n - 1, 2))
    f = Fraction(shaded, radii[-1] ** 2)
    return f.denominator - f.numerator


def check(r0=4, step=2, n=6):
    radii = [r0 + step * k for k in range(n)]
    R = radii[-1]
    N = 1200
    h = 2 * R / N
    inside = shaded = 0
    for i in range(N):
        for j in range(N):
            x, y = -R + (i + 0.5) * h, (j + 0.5) * h        # circles tangent at the origin, centres on the y-axis
            if x * x + (y - R) ** 2 > R * R:
                continue
            inside += 1
            k = next(k for k, r in enumerate(radii) if x * x + (y - r) ** 2 <= r * r)
            shaded += k == 0 or k % 2 == 0
    f = Fraction(shaded, inside).limit_denominator(100)
    return f.denominator - f.numerator
