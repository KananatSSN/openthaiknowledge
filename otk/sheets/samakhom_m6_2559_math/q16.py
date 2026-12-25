"""ข้อ 16 — over x³ − x the top is 10x + 4 + a, so a = −4, and the limit is 10/(−1) = −10: −14.

``p`` and ``q`` are the 3 and 7. ``check`` finds the a that keeps the value small near 0."""
PARAMS = {'p': 3, 'q': 7}
ANSWER = -14
VARIANTS = [{'p': 1, 'q': 1}, {'p': 5, 'q': -2}, {'p': -4, 'q': 9}]


def solve(p, q):
    return (p - q) - (p + q)


def check(p, q):
    g = lambda x, a: p / (x * x + x) + q / (x * x - x) + a / (x ** 3 - x)
    h = 1e-4
    a = next(a for a in range(-50, 51) if abs(g(h, a)) < 1000)
    return a + round((g(h, a) + g(-h, a)) / 2, 4)
