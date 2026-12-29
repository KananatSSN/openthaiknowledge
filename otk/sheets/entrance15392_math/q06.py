"""ข้อ 6 — g(f(x)) = 1/(1 + |1 + |x||) = 1/(2 + |x|).

``check`` compares the options at several numbers."""
PARAMS = {'c': 1}                               # f(x) = c + |x|
ANSWER = '4'
VARIANTS = [{'c': 0.5}]


def solve(c=1):
    return {2: '4', 1: '3'}[2 * c]


def check(c=1):
    def f(x):
        return c + abs(x)
    X = (-3, -0.5, 0, 1, 2.5)
    opts = (lambda x: 1 + abs(x), lambda x: 2 + abs(x), lambda x: 1 / (1 + abs(x)), lambda x: 1 / (2 + abs(x)))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(o(x) - 1 / f(f(x))) < 1e-12 for x in X))
