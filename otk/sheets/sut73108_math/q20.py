"""ข้อ 20 — L⁻¹{1/(s² + p s + q)} with real roots (p = −4, q = −5): (e^{5x} − e^{−x})/6.

Roots r₁ > r₂ of s² + ps + q; partial fractions give f = (e^{r₁x} − e^{r₂x})/(r₁ − r₂).
The answer is (r₁, A₁, r₂, A₂) for A₁e^{r₁x} + A₂e^{r₂x}: (5, 1/6, −1, −1/6).

``check`` integrates f″ + p f′ + q f = 0, f(0) = 0, f′(0) = 1 (the inverse transform of
1/(s² + ps + q)) with RK4 and fits the samples to the two exponentials.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"p": -4.0, "q": -5.0}
ANSWER = (5.0, 1 / 6, -1.0, -1 / 6)
VARIANTS = [{"q": 3.0}, {"p": 1.0, "q": -6.0}, {"p": 0.0, "q": -4.0}]
TOL = 1e-7


def solve(p=-4.0, q=-5.0):
    d = math.sqrt(p * p - 4 * q)
    r1, r2 = (-p + d) / 2, (-p - d) / 2
    return (r1, 1 / (r1 - r2), r2, -1 / (r1 - r2))


def check(p=-4.0, q=-5.0):
    d = math.sqrt(p * p - 4 * q)
    r1, r2 = (-p + d) / 2, (-p - d) / 2
    xs = sample(0.0, 0.6)
    ys = trajectory(lambda x, s: [s[1], -p * s[1] - q * s[0]], 0.0, [0.0, 1.0], xs)
    a1, a2 = project(xs, ys, [lambda x: math.exp(r1 * x), lambda x: math.exp(r2 * x)])
    return (r1, a1, r2, a2)
