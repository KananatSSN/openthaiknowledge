"""ข้อ 18 — dy/dx = x²(y − 1)³, y(0) = y₀ (2): −1/(2(y − 1)²) = x³/3 + C, so 1/(y − 1)² = 1/(y₀ − 1)² − (2/3)x³ and
y = 1 + √(3/(3 − 2x³)). The answer is (A, B) in 1/(y − 1)² = A + Bx³: (1, −2/3).

``check`` integrates with RK4 and fits 1/(y − 1)² on {1, x³}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": 2.0}
ANSWER = (1.0, -2 / 3)
VARIANTS = [{"y0": 3.0}, {"y0": 1.5}, {"y0": 0.5}]
TOL = 1e-7


def solve(y0=2.0):
    return (1 / (y0 - 1) ** 2, -2 / 3)


def check(y0=2.0):
    xs = sample(0.0, 0.6)
    ys = trajectory(lambda x, s: [x * x * (s[0] - 1) ** 3], 0.0, [y0], xs)
    return project(xs, [1 / (y - 1) ** 2 for y in ys], [lambda x: 1.0, lambda x: x ** 3])
