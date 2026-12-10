"""ข้อ 14 — y = sin 2x − eˣ: y″ = −4 sin 2x − eˣ, which is −1 at x = 0.

The answer is y″ at x₀ for sin(kx) − eˣ. ``check`` differentiates twice numerically."""

PARAMS = {'k': 2.0, 'x0': 0.0}
ANSWER = -1.0
VARIANTS = [{'x0': 1.0}, {'k': 3.0, 'x0': 0.5}, {'k': 1.0, 'x0': -1.0}]
TOL = 1e-6


def solve(k=2.0, x0=0.0):
    import math
    return -k * k * math.sin(k * x0) - math.exp(x0)


def check(k=2.0, x0=0.0):
    import math
    from otk.sheets.buu73217_math._num import deriv2
    return deriv2(lambda x: math.sin(k * x) - math.exp(x), x0)
