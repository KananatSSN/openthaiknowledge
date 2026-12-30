"""ข้อ 52 — a(1/2 − 1/3) = 1 gives a = 6 and b = 6(1/3 − 1/4) = 1/2: a + b = 13/2.

``check`` integrates numerically; n is the power in x − xⁿ."""
PARAMS = {'n': 2}
ANSWER = 13 / 2
VARIANTS = [{'n': 3}]
TOL = 1e-7


def solve(n=2):
    a = 1 / (1 / 2 - 1 / (n + 1))
    return a + a * (1 / 3 - 1 / (n + 2))


def check(n=2):
    m = 1000

    def integral(g):
        return sum((1 if k in (0, m) else 4 if k % 2 else 2) * g(k / m) for k in range(m + 1)) / (3 * m)
    a = 1 / integral(lambda x: x - x ** n)
    return a + integral(lambda x: x * a * (x - x ** n))
