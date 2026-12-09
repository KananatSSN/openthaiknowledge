"""ข้อ 24 — lim_{x→2⁻}(2 − x)/(x³ − c x − (8 − 2c)) (c = 2): the cubic vanishes at 2 and equals (x − 2)(x² + 2x + 4 − c), so the
limit is −1/(12 − c) = −1/10.

The answer is −1/(12 − c). ``check`` evaluates just left of 2.
"""

PARAMS = {"c": 2.0}
ANSWER = -0.1
VARIANTS = [{"c": 0.0}, {"c": 4.0}, {"c": -3.0}]
TOL = 1e-7


def solve(c=2.0):
    return -1 / (12 - c)


def check(c=2.0):
    def f(x):
        return (2 - x) / (x ** 3 - c * x - (8 - 2 * c))

    h1, h2 = 1e-4, 5e-5
    return 2 * f(2 - h2) - f(2 - h1)            # one Richardson step on the one-sided values
