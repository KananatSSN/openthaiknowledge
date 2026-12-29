"""ข้อ 6 — (5 · 10 + 2 · 6)/100.

``check`` takes a quotient for an f that fits."""
PARAMS = {'f': -2, 'df': 5}
ANSWER = 0.62
TOL = 1e-6
VARIANTS = [{'f': 5}, {'df': 2}]


def solve(f=-2, df=5):
    return (df * 10 - f * 6) / 100


def check(f=-2, df=5):
    def g(x):
        return (f + df * (x - 3) + (x - 3) ** 2) / (x * x + 1)
    return (g(3 + 1e-5) - g(3 - 1e-5)) / 2e-5
