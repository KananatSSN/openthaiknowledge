"""ข้อ 7 — f′(x) = 2(x² − 4x − 5)(2x − 4) = 4(x + 1)(x − 5)(x − 2) < 0 for x < −1 or 2 < x < 5: −5, …, −2 and 3, 4.

``check`` measures the slope at each whole number."""
PARAMS = {'p': 4, 'q': 5, 'lo': -5, 'hi': 10}
ANSWER = 6
VARIANTS = [{'lo': -9}, {'p': 6, 'q': 7, 'lo': 0}]


def solve(p=4, q=5, lo=-5, hi=10):
    return sum(2 * (x * x - p * x - q) * (2 * x - p) < 0 for x in range(lo, hi + 1))


def check(p=4, q=5, lo=-5, hi=10):
    def f(x):
        return (x * x - p * x - q) ** 2
    h = 1e-4
    return sum(f(x + h) - f(x - h) < -1e-6 for x in range(lo, hi + 1))
