"""ข้อ 48 — −(√(x + 2) + 3)/(4 + 2∛(x + 1) + ∛(x + 1)²) → −6/12 = −1/2.

``check`` evaluates on both sides; r is the number the square root tends to, with x + r² − 7 under it."""
PARAMS = {'r': 3}
ANSWER = -1 / 2
VARIANTS = [{'r': 5}]
TOL = 1e-5


def solve(r=3):
    return -2 * r / 12


def check(r=3):
    def f(x):
        return (2 - (x + 1) ** (1 / 3)) / ((x + r * r - 7) ** 0.5 - r)
    h = 1e-4
    return (f(7 - h) + f(7 + h)) / 2
