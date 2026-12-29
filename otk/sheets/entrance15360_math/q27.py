"""ข้อ 27 — g′(x) = 2x f(x) + x² f′(x): g′(2) = 12 + 0 and g′(1) = 8 − 3, so the integral is 7.

``check`` builds the cubic f with these values and integrates g″."""
PARAMS = {'low': 3, 'value': 4, 'slope': -3}
ANSWER = 7
VARIANTS = [{'low': 5, 'value': 6}, {'slope': -1}]
TOL = 1e-6


def solve(low=3, value=4, slope=-3):
    return 4 * low - (2 * value + slope)


def check(low=3, value=4, slope=-3):
    # f(x) = low + (x − 2)²(p + q(x − 1)): f(1) = low + p, f′(1) = −2p + q
    p = value - low
    q = slope + 2 * p

    def g(x):
        return x * x * (low + (x - 2) ** 2 * (p + q * (x - 1)))
    n, h, e = 200, 1 / 200, 1e-3

    def bend(x):
        return (-g(x + 2 * e) + 16 * g(x + e) - 30 * g(x) + 16 * g(x - e) - g(x - 2 * e)) / (12 * e * e)
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * bend(1 + i * h) for i in range(n + 1))
