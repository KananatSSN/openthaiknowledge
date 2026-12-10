"""ข้อ 3 — f = (x² − 4)/(2x − 8) for x < 2 and 2x + 1 for x ≥ 2: near 3 only the second piece applies, so the limit is 7.

The answer is lim f at x₀ for the right piece mx + c (x ≥ 2). ``check`` evaluates the piecewise function on both sides."""

PARAMS = {'m': 2, 'c': 1, 'x0': 3}
ANSWER = 7
VARIANTS = [{'x0': 5}, {'m': -1}, {'m': 3, 'c': -4, 'x0': 4}]


def solve(m=2, c=1, x0=3):
    return m * x0 + c


def check(m=2, c=1, x0=3):
    f = lambda x: (x * x - 4) / (2 * x - 8) if x < 2 else m * x + c
    v = (f(x0 - 1e-9) + f(x0 + 1e-9)) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
