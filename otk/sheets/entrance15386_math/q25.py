"""ข้อ 25 — 7/3 + ½ + 16 − 16/3 + ½ = 14.

``check`` uses Simpson's rule, with x = t² in the second integral."""
PARAMS = {'c': 4}
ANSWER = 14
TOL = 1e-7
VARIANTS = [{'c': 1}, {'c': 2}]


def solve(c=4):
    return 7 / 3 + 1 / 2 + c * c - 4 * c / 3 + 1 / 2


def check(c=4):
    def area(f, a, b, n=400):
        h = (b - a) / n
        return h / 6 * sum(f(a + i * h) + 4 * f(a + (i + 0.5) * h) + f(a + (i + 1) * h) for i in range(n))
    return area(lambda x: (x ** 4 + 1) / x ** 2, 1, 2) + area(lambda t: (c - t) ** 2 * 2 * t, 0, 1)
