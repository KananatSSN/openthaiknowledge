"""ข้อ 31 — 6x + 7y − 3x + 12y = 3x + 19y; the answer is the pair of coefficients.

px + qy − k(x − ry). ``check`` evaluates at (1, 0) and (0, 1)."""

PARAMS = {'p': 6, 'q': 7, 'k': 3, 'r': 4}
ANSWER = (3, 19)
VARIANTS = [{'k': 2}, {'q': -1, 'r': 5}, {'p': 1, 'k': 4, 'r': -2}]


def solve(p=6, q=7, k=3, r=4):
    return (p - k, q + k * r)


def check(p=6, q=7, k=3, r=4):
    def f(x, y):
        return p * x + q * y - k * (x - r * y)

    return (f(1, 0), f(0, 1))
