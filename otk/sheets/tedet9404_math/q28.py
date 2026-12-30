"""ข้อ 28 — 35 · 37 − 24 · 25.

``check`` looks for the numbers with Pythagoras; n is the even number."""
PARAMS = {'n': 12}
ANSWER = 695
VARIANTS = [{'n': 14}]


def solve(n=12):
    a, b = (49 - 1) // 2, (49 + 1) // 2
    half = n * n // 2
    c, d = (half - 2) // 2, (half + 2) // 2
    return c * d - a * b


def check(n=12):
    other = lambda x, gap: next(k * (k + gap) for k in range(1, 5000) if x * x + k * k == (k + gap) ** 2)
    return other(n, 2) - other(7, 1)

