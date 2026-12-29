"""ข้อ 26 — for x > 4, f(x) = −(4 + x) and tends to −8, so 16k + 2 = −8, k = −5/8; f′(5) = −1 and f′(−1) = 2k(−1) + 1 = 9/4.

``check`` measures the slopes on the two formulas."""
PARAMS = {'c': 4, 'at': 5}
ANSWER = 2.25
VARIANTS = [{'c': 2}, {'at': 3}]


def coefficient(c):
    return (-2 * c - c + 2) / (c * c)


def solve(c=4, at=5):
    k = coefficient(c)

    def slope(x):
        return -1 if x > c else 2 * k * x + 1
    return slope(slope(at))


def check(c=4, at=5):
    def f(x):
        return (c * c - x * x) / (x - c) if x > c else (limit - c + 2) / (c * c) * x * x + x - 2
    limit = 2 * ((c * c - (c + 1e-5) ** 2) / 1e-5) - (c * c - (c + 2e-5) ** 2) / 2e-5
    h = 1e-3

    def slope(x):
        return (f(x + h) - f(x - h)) / (2 * h)
    return round(slope(round(slope(at), 5)), 5)
