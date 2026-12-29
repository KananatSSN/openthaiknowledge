"""ข้อ 5 — v(3) = 3 and v′(3) = 4: (3 · 3 + 9 · 4)/9 = 5.

``check`` takes a quotient for a u that fits."""
PARAMS = {'u': -9, 'du': 3}
ANSWER = 5
TOL = 1e-6
VARIANTS = [{'u': 9}, {'du': 6}]


def solve(u=-9, du=3):
    return (3 * du - u * 4) / 9


def check(u=-9, du=3):
    def f(x):
        return (u + du * (x - 3) + 2 * (x - 3) ** 2) / (x * x - 2 * x)
    return (f(3 + 1e-5) - f(3 - 1e-5)) / 2e-5
