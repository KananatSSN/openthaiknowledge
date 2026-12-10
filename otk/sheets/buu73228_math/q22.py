"""ข้อ 14 — y = √t + 2, x = t^(3/2) + 1: dy/dx = (1/(2√t))/((3/2)√t) = 1/(3t), d²y/dx² = (−1/(3t²))/((3/2)√t) = −2/(9t^(5/2)); at t = 1, −2/9.

The answer is d²y/dx² at t₀. ``check`` writes y as a function of x and differentiates twice numerically."""

PARAMS = {'t0': 1.0}
ANSWER = -0.2222222222222222
VARIANTS = [{'t0': 4.0}, {'t0': 0.25}, {'t0': 2.0}]
TOL = 1e-6
NOTE = 'y is read as √t + 2, as the transcript reads it.'


def solve(t0=1.0):
    return -2 / (9 * t0 ** 2.5)


def check(t0=1.0):
    from otk.sheets.buu73217_math._num import deriv2
    y = lambda x: (x - 1) ** (1 / 3) + 2       # t = (x − 1)^(2/3), √t = (x − 1)^(1/3)
    return deriv2(y, t0 ** 1.5 + 1, h=1e-3 * t0)
