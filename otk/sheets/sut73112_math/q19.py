"""ข้อ 19 — L⁻¹{(c s + d)/(s² + p s + q)} with real roots (c = 1, d = 0, p = 4, q = −5).

Roots r₁ > r₂; residues A_i = (c r_i + d)/(r_i − r_j): (eˣ + 5e^{−5x})/6. The answer is
(r₁, A₁, r₂, A₂) = (1, 1/6, −5, 5/6). ``check`` integrates f″ + p f′ + q f = 0 with
f(0) = c, f′(0) = d − pc by RK4 and fits the two exponentials.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"c": 1.0, "d": 0.0, "p": 4.0, "q": -5.0}
ANSWER = (1.0, 1 / 6, -5.0, 5 / 6)
VARIANTS = [{"d": 2.0}, {"p": 1.0, "q": -6.0}, {"c": 2.0, "q": 3.0}]
TOL = 1e-7


def solve(c=1.0, d=0.0, p=4.0, q=-5.0):
    disc = math.sqrt(p * p - 4 * q)
    r1, r2 = (-p + disc) / 2, (-p - disc) / 2
    return (r1, (c * r1 + d) / (r1 - r2), r2, (c * r2 + d) / (r2 - r1))


def check(c=1.0, d=0.0, p=4.0, q=-5.0):
    disc = math.sqrt(p * p - 4 * q)
    r1, r2 = (-p + disc) / 2, (-p - disc) / 2
    xs = sample(0.0, 0.4)
    ys = trajectory(lambda x, s: [s[1], -p * s[1] - q * s[0]], 0.0, [c, d - p * c], xs)
    a1, a2 = project(xs, ys, [lambda x: math.exp(r1 * x), lambda x: math.exp(r2 * x)])
    return (r1, a1, r2, a2)
