"""ข้อ 53 — b = 1/2 and c = 6(1/4 − 1/5) = 3/10: b + c = 4/5.

``check`` integrates numerically; n is the power in x − xⁿ."""
PARAMS = {'n': 2}
ANSWER = 4 / 5
VARIANTS = [{'n': 3}]
TOL = 1e-7


def solve(n=2):
    a = 1 / (1 / 2 - 1 / (n + 1))
    return a * (1 / 3 - 1 / (n + 2)) + a * (1 / 4 - 1 / (n + 3))


def check(n=2):
    m = 1000

    def integral(g):
        return sum((1 if k in (0, m) else 4 if k % 2 else 2) * g(k / m) for k in range(m + 1)) / (3 * m)
    whole = integral(lambda x: x - x ** n)
    return integral(lambda x: (x + x * x) * (x - x ** n)) / whole
