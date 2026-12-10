"""ข้อ 10 — y = c₁x + c₂x⁻³, y(1) = y₀, y′(1) = v₀ (0, 2): c₁ + c₂ = y₀, c₁ − 3c₂ = v₀, so c₂ = (y₀ − v₀)/4,
c₁ = y₀ − c₂: y = (x − x⁻³)/2. The answer is (c₁, c₂) = (1/2, −1/2).

``check`` integrates the equation with RK4 and fits {x, x⁻³}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": 0.0, "v0": 2.0}
ANSWER = (0.5, -0.5)
VARIANTS = [{"y0": 1.0}, {"v0": -1.0}, {"y0": 2.0, "v0": 0.0}]
TOL = 1e-7


def solve(y0=0.0, v0=2.0):
    c2 = (y0 - v0) / 4
    return (y0 - c2, c2)


def check(y0=0.0, v0=2.0):
    xs = sample(1.0, 2.0)
    ys = trajectory(lambda x, s: [s[1], -3 * s[1] / x + 3 * s[0] / (x * x)], 1.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: x, lambda x: x ** -3])
