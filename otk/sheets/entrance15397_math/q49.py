"""ข้อ 49 — Means 30 and 12, together 24; x₁ = 13.2 + 36, x₂ = 2 + 144: (10·49.2 + 5·146)/15 = 81.47.

``check`` takes the variance of the fifteen marks."""
PARAMS = {'shift': 0}                           # added to every mark of the second group
ANSWER = 81.47
VARIANTS = [{'shift': 18}]
_A, _B = (25, 31, 28, 25, 34, 28, 28, 31, 34, 36), (14, 13, 12, 11, 10)


def solve(shift=0):
    m1, m2 = 30, 12 + shift
    m = (10 * m1 + 5 * m2) / 15
    x1, x2 = 9132 / 10 - 900 + (m1 - m) ** 2, 730 / 5 - 144 + (m2 - m) ** 2
    return round((10 * x1 + 5 * x2) / 15, 2)


def check(shift=0):
    v = _A + tuple(x + shift for x in _B)
    m = sum(v) / 15
    return round(sum((x - m) ** 2 for x in v) / 15, 2)
