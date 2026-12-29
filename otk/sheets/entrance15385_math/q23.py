"""ข้อ 23 — F⁻¹(y) = (y − 1)², so the slope at 2 is 2.

``check`` takes a quotient of values found by halving."""
PARAMS = {'y': 2}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'y': 3}, {'y': 2.5}]


def solve(y=2):
    return 2 * (y - 1)


def check(y=2):
    def back(v):
        lo, hi = 0.0, 100.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m ** 0.5 + 1 < v else (lo, m)
        return lo
    return (back(y + 1e-4) - back(y - 1e-4)) / 2e-4
