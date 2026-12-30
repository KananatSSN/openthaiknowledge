"""ข้อ 119 — −7(x + 2) over −25(x + 2)/12 gives 84/25.

``check`` evaluates on both sides of −2; c is the constant −6 written as 6, with the linear coefficient adjusted."""
PARAMS = {'c': 6}
ANSWER = 84 / 25
VARIANTS = [{'c': 2}]
TOL = 1e-5


def solve(c=6):
    # numerator (x + 2)(2x − c/2): at −2 the second factor is −4 − c/2
    return (4 + c / 2) * 12 / 25


def check(c=6):
    def root(v):
        return abs(v) ** (1 / 3) * (1 if v > 0 else -1)

    def f(x):
        return (2 * x * x + (4 - c / 2) * x - c) / (root(6 - x) - 2 * root(3 * x + 7))
    h = 1e-4
    return (f(-2 - h) + f(-2 + h)) / 2
