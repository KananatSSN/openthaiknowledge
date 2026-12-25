"""ข้อ 49 — f(n + 1) = f(n) + 4 + 4n, so f(n) = 2n² + 2n and f(20) = 840.

f(1) = ``one``, the coefficient of xy is ``k``. ``check`` splits n in halves with the printed rule."""
PARAMS = {'one': 4, 'k': 4, 'n': 20}
ANSWER = 840
VARIANTS = [{'n': 7}, {'one': 1, 'k': 2}, {'k': 3, 'n': 33}]


def solve(one, k, n):
    return n * one + k * n * (n - 1) // 2


def check(one, k, n):
    def f(m):
        if m == 1:
            return one
        x, y = m // 2, m - m // 2
        return f(x) + f(y) + k * x * y
    return f(n)
