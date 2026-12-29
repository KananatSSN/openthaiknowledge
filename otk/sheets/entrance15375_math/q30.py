"""ข้อ 30 — a²/2 = ((a − 1)/2)² + 1 gives a² + 2a = 5, so (a + 1)² = 6.

f(x) = 2x + c. ``check`` halves an interval of a on the equation as printed."""
PARAMS = {'c': 1}
ANSWER = 6
VARIANTS = [{'c': 2}, {'c': 0}]


def solve(c=1):
    # (a² + 1 − c)/2 = (a − c)²/4 + 1, that is a² + 2ca = c² + 2c + 2
    root = -c + (2 * c * c + 2 * c + 2) ** 0.5
    return (root + 1) ** 2


def check(c=1):
    def inv(y):
        return (y - c) / 2

    def g(x):
        return x * x + 1
    lo, hi = -c, 50.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if inv(g(a)) < g(inv(a)) else (lo, a)
    return (lo + 1) ** 2
