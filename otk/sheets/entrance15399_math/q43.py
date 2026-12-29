"""ข้อ 43 — 100 and 305 pull the mean to 70.50, so the median (40 + 42)/2 = 41 is used.

``check`` finds the middle by counting."""
PARAMS = {'n': 10}                              # the first n amounts
ANSWER = 41
VARIANTS = [{'n': 9}]
_X = (30, 32, 28, 35, 42, 45, 40, 48, 100, 305)


def solve(n=10):
    x = sorted(_X[:n])
    return (x[(n - 1) // 2] + x[n // 2]) / 2


def check(n=10):
    x = _X[:n]
    mid = [m / 2 for m in range(700) if 2 * sum(v < m / 2 for v in x) <= n and 2 * sum(v > m / 2 for v in x) <= n]
    return (min(mid) + max(mid)) / 2
