"""ข้อ 18 — 2x³ − 1 = (2x − 1)³ gives 6x(x − 1)² = 0, so a = 0: f(0) = −1 < g(0) = 0, and the squares are 1 > 0.

``check`` finds the solutions on a net and tests the options; largest = True takes the largest solution for a."""
PARAMS = {'largest': False}
ANSWER = 'f(a) < g(a)'
VARIANTS = [{'largest': True}]


def solve(largest=False):
    # the largest solution is 1, where both values are 1
    return 'f(a) = g(a)' if largest else 'f(a) < g(a)'


def check(largest=False):
    def f(x):
        return 2 * x - 1

    def g(x):
        return x ** 3
    xs = [k / 64 for k in range(-640, 641)]
    zeros = [x for x in xs if f(g(x)) == g(f(x))]
    d = [f(g(x)) - g(f(x)) for x in xs]
    assert sum(a * b < 0 for a, b in zip(d, d[1:])) == 0       # no solution between the points of the net
    a = max(zeros) if largest else min(zeros)
    options = {'f(a) < g(a)': f(a) < g(a), 'f(a) = g(a)': f(a) == g(a), 'f(a) > g(a)': f(a) > g(a), '(f(a))² < (g(a))²': f(a) ** 2 < g(a) ** 2}
    return ', '.join(k for k, ok in options.items() if ok)
