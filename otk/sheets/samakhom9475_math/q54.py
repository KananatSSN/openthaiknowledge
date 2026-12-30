"""ข้อ 54 — c = 3/10 and d = c − b² = 3/10 − 1/4 = 1/20: c + d = 7/20.

``check`` integrates (x − b)²f numerically; n is the power in x − xⁿ."""
PARAMS = {'n': 2}
ANSWER = 7 / 20
VARIANTS = [{'n': 3}]
TOL = 1e-7


def solve(n=2):
    a = 1 / (1 / 2 - 1 / (n + 1))
    b, c = a * (1 / 3 - 1 / (n + 2)), a * (1 / 4 - 1 / (n + 3))
    return 2 * c - b * b


def check(n=2):
    m = 1000

    def integral(g):
        return sum((1 if k in (0, m) else 4 if k % 2 else 2) * g(k / m) for k in range(m + 1)) / (3 * m)
    whole = integral(lambda x: x - x ** n)
    b = integral(lambda x: x * (x - x ** n)) / whole
    return integral(lambda x: (x * x + (x - b) ** 2) * (x - x ** n)) / whole
