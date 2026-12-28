"""ข้อ 21 — Sum 4 and product −21: x² − 4x − 21 = 0; the answer is (coefficient of x, constant).

Roots p and q. ``check`` expands from values of (x − p)(x − q)."""

PARAMS = {'p': -3, 'q': 7}
ANSWER = (-4, -21)
VARIANTS = [{'p': 3}, {'q': -5}, {'p': 6, 'q': 2}]


def solve(p=-3, q=7):
    return (-(p + q), p * q)


def check(p=-3, q=7):
    def f(x):
        return (x - p) * (x - q)

    return (f(1) - 1 - f(0), f(0))
