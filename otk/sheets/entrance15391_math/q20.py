"""ข้อ 20 — k = 4 and f(x) = x⁴ − 5x² + 6x + 1, so f(−1) = −9.

``check`` integrates f′ from 0 to −1 by Simpson's rule, exact for a cubic."""
PARAMS = {'c': 6}
ANSWER = -9
VARIANTS = [{'c': 2}]


def solve(c=6):
    k = 10 - c
    return k / 4 - 5 - c + 1


def check(c=6):
    k = next(k for k in range(-50, 51) if k - 10 + c == 0)

    def d(x):
        return k * x ** 3 - 10 * x + c
    return 1 - (d(0) + 4 * d(-0.5) + d(-1)) / 6
