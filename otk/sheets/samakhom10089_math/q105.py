"""ข้อ 105 — 11/6 above the axis and 13/6 below it: 24/6 = 4.

``check`` adds |f| by midpoints; k is the end of the second strip."""
PARAMS = {'k': 1}
ANSWER = 4
VARIANTS = [{'k': 2}]
TOL = 1e-6


def solve(k=1):
    return 11 / 6 - (k ** 3 / 3 - k * k / 2 - 2 * k)


def check(k=1):
    def area(a, b, n=20000):
        h = (b - a) / n
        return h * sum(abs((a + (i + 0.5) * h) ** 2 - (a + (i + 0.5) * h) - 2) for i in range(n))
    return area(-2, -1) + area(0, k)
