"""ข้อ 31 — 5x − 5y + 8x − 20y = 13x − 25y; the answer is the pair of coefficients.

px + qy + k(rx + sy). ``check`` evaluates at (1, 0) and (0, 1)."""

PARAMS = {'p': 5, 'q': -5, 'k': 4, 'r': 2, 's': -5}
ANSWER = (13, -25)
VARIANTS = [{'k': -3}, {'p': 0, 'r': 7}, {'q': 6, 's': 1, 'k': 2}]


def solve(p=5, q=-5, k=4, r=2, s=-5):
    return (p + k * r, q + k * s)


def check(p=5, q=-5, k=4, r=2, s=-5):
    def f(x, y):
        return p * x + q * y + k * (r * x + s * y)

    return (f(1, 0), f(0, 1))
