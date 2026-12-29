"""ข้อ 22 — f(1) = 1, and F′ = 3f²f′/(2F) = 12/8.

``check`` takes a quotient for an f that fits."""
PARAMS = {'F1': 4, 'df': 4}
ANSWER = 1.5
TOL = 1e-6
VARIANTS = [{'df': 8}, {'F1': 23 ** 0.5}]


def solve(F1=4, df=4):
    f = (F1 * F1 - 15) ** (1 / 3)
    return 3 * f * f * df / (2 * F1)


def check(F1=4, df=4):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (m ** 3 + 15) ** 0.5 < F1 else (lo, m)

    def big(x):
        return ((lo + df * (x - 1) + (x - 1) ** 2) ** 3 + 15) ** 0.5
    return (big(1 + 1e-5) - big(1 - 1e-5)) / 2e-5
