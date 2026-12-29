"""ข้อ 5 — with t = x^(5/6): t² − 31t − 32 = 0, t = 32 and x = 2⁶.

``check`` halves for x in the printed roots."""
PARAMS = {'a': 31, 'b': 32}
ANSWER = 64
TOL = 1e-7
VARIANTS = [{'a': 1, 'b': 12}, {'a': 7, 'b': 8}]


def solve(a=31, b=32):
    t = (a + (a * a + 4 * b) ** 0.5) / 2
    return t ** (6 / 5)


def check(a=31, b=32):
    def f(x):
        return (x ** 3 * x ** (1 / 3)) ** 0.5 - a * (x * x * x ** 0.5) ** (1 / 3) - b
    lo, hi = 1.0, 10000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) < 0 else (lo, x)
    return lo
