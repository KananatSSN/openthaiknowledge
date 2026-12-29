"""ข้อ 19 — g(2) = −2 and g′(2) = −6, so (−6 · 2 + 2 · 2)/4 = −2.

``check`` takes a small quotient with a straight f."""
PARAMS = {'f': 2, 'df': 2}
ANSWER = -2
TOL = 1e-6
VARIANTS = [{'df': 8}, {'f': 4}]


def solve(f=2, df=2):
    g, dg = f - 4, df - 8
    return (dg * f - g * df) / f ** 2


def check(f=2, df=2):
    def ratio(x):
        v = f + df * (x - 2)
        return (v - x ** 3 + x * x) / v
    h = 1e-5
    return (ratio(2 + h) - ratio(2 - h)) / (2 * h)
