"""ข้อ 1 — 84 = 4 · 21, so 21 must be cancelled.

``check`` tries the numerators by dividing out tens; n is the 84."""
PARAMS = {'n': 84}
ANSWER = 21
VARIANTS = [{'n': 60}]


def solve(n=84):
    while n % 2 == 0:
        n //= 2
    while n % 5 == 0:
        n //= 5
    return n


def check(n=84):
    return next(a for a in range(1, n + 1) if 10 ** 12 * a % n == 0)

