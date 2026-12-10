"""ข้อ 20 — a ball filling a cylinder of height 2r: (4/3)πr³ ÷ 2πr³ = 2/3.

The answer is the ratio. ``check`` integrates the ball's slices numerically."""

PARAMS = {'r': 3.0}
ANSWER = 2 / 3
VARIANTS = [{'r': 1.0}, {'r': 5.0}, {'r': 0.5}]
TOL = 1e-6


def solve(r=3.0):
    import math
    return (4 / 3 * math.pi * r ** 3) / (math.pi * r * r * 2 * r)


def check(r=3.0):
    import math
    n = 100000
    ball = sum(math.pi * (r * r - (-r + (i + 0.5) * 2 * r / n) ** 2) for i in range(n)) * 2 * r / n
    return ball / (math.pi * r * r * 2 * r)
