"""ข้อ 40 — 3000 + 80·25 − 4·25^(3/2) = 4,500.

``check`` adds the rate over small steps."""
PARAMS = {'x': 25}
ANSWER = 4500
VARIANTS = [{'x': 16}]


def solve(x=25):
    return 3000 + 80 * x - 4 * x ** 1.5


def check(x=25):
    n, r = 100, x ** 0.5

    def g(u):                                   # x = u², dx = 2u du
        return (80 - 6 * u) * 2 * u
    h = r / n
    return 3000 + sum(g(k * h) + 4 * g((k + 0.5) * h) + g((k + 1) * h) for k in range(n)) * h / 6
