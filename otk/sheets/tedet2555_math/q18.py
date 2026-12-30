"""ข้อ 18 — 25 + 625 + 5 = 655.

``check`` climbs through the squares; t is the 655."""
PARAMS = {'t': 655}
ANSWER = 25
VARIANTS = [{'t': 276}]


def solve(t=655):
    return next(n for n in range(1, t) if n + n * n < t and (t - n - n * n) ** 2 == n)


def check(t=655):
    k = 1
    while k ** 2 + k ** 4 + k < t:
        k += 1
    return k * k if k ** 2 + k ** 4 + k == t else None

