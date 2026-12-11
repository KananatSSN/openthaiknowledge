"""ข้อ 10 — f(2) = 1 − 5 = −4 and f′(2) = 2(2 − 1) = 2; f′(−4) = 2(−4 + 1) = −6. By the chain rule (f∘f)′(2) = −6 · 2 = −12.

The answer is (f∘f)′(x₀). ``check`` differentiates f∘f numerically."""

PARAMS = {'x0': 2, 'c': 5}
ANSWER = -12
TOL = 1e-5
VARIANTS = [{'x0': 3}, {'x0': -3, 'c': 2}, {'x0': 1.5, 'c': 7}]


def _f(x, c):
    if x < -1:
        return (x + 1) ** 2 - c
    if x <= 1:
        return -c
    return (x - 1) ** 2 - c


def _fp(x):
    if x < -1:
        return 2 * (x + 1)
    if x <= 1:
        return 0
    return 2 * (x - 1)


def solve(x0=2, c=5):
    return _fp(_f(x0, c)) * _fp(x0)


def check(x0=2, c=5):
    h = 1e-6
    g = lambda x: _f(_f(x, c), c)
    return (g(x0 + h) - g(x0 - h)) / (2 * h)
