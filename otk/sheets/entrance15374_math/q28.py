"""ข้อ 28 — f(x) = x² − 1/x − 2, g(x) = x³ − 1 − 2x and g′(3) = 27 − 2 = 25.

``check`` integrates 2x + 1/x² by thin strips to get f, then measures the slope of x f(x)."""
PARAMS = {'start': -2, 'at': 3}
ANSWER = 25
VARIANTS = [{'start': 1}, {'at': 2}]
TOL = 1e-6


def solve(start=-2, at=3):
    return 3 * at * at + start


def check(start=-2, at=3):
    def f(x):
        n = 2000
        h = (x - 1) / n
        return start + h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * (2 * (1 + i * h) + 1 / (1 + i * h) ** 2)
                                   for i in range(n + 1))
    e = 1e-3
    return ((at + e) * f(at + e) - (at - e) * f(at - e)) / (2 * e)
