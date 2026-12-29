"""ข้อ 44 — g(2) = 3, and f′(2) = 2g(2) + g′(2) = 4.

``check`` tries whole slopes for g and takes the quotient of f."""
PARAMS = {'f2': 3, 'd2': 4}
ANSWER = -2
VARIANTS = [{'f2': 1}, {'d2': 9}]


def solve(f2=3, d2=4):
    return d2 - 2 * f2


def check(f2=3, d2=4):
    def slope(m):
        def f(x):
            return (x - 1) ** 2 * (f2 + m * (x - 2) + (x - 2) ** 2)
        return (f(2 + 1e-5) - f(2 - 1e-5)) / 2e-5
    return next(m for m in range(-50, 51) if abs(slope(m) - d2) < 1e-3)
