"""ข้อ 9 — 2012 ⊗ 2011 = 4023 and 2011 ⊗ 2010 = 4021, and 4023² − 4021² = 2 · 8044 = 16088.

``check`` squares the numbers; n is the 2012."""
PARAMS = {'n': 2012}
ANSWER = 16088
VARIANTS = [{'n': 100}]


def solve(n=2012):
    return 2 * ((2 * n - 1) + (2 * n - 3))


def check(n=2012):
    def op(a, b):
        return a * a - b * b
    return op(op(n, n - 1), op(n - 1, n - 2))

