"""ข้อ 24 — (108 · 3 − 27g′)/9 = 3 gives g′ = 11.

``check`` tries whole slopes for g and takes the quotient of f."""
PARAMS = {'g': 3, 'df': 3}
ANSWER = 11
VARIANTS = [{'df': 9}, {'df': 0}]


def solve(g=3, df=3):
    return (108 * g - df * g * g) / 27


def check(g=3, df=3):
    def slope(m):
        def f(x):
            return (x * x - 1) ** 3 / (g + m * (x - 2))
        return (f(2 + 1e-5) - f(2 - 1e-5)) / 2e-5
    return next(m for m in range(-50, 51) if abs(slope(m) - df) < 1e-3)
