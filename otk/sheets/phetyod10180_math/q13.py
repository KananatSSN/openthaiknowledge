"""ข้อ 13 — The sum is 1/x² = 16, so x = ±1/4 and the absolute values add to 1/2.

``check`` adds the series and bisects."""
PARAMS = {'s': 16}
ANSWER = 0.5
VARIANTS = [{'s': 25}]


def solve(s=16):
    return 2 / s ** 0.5


def check(s=16):
    def total(x):
        t, term = 0, 1
        for _ in range(1500):
            t += term
            term *= 1 - x * x
        return t
    lo, hi = 0.1, 1.0
    for _ in range(50):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if total(x) > s else (lo, x)
    return 2 * lo
