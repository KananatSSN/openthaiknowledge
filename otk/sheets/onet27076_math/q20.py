"""ข้อ 20 — The five numbers are 8, 10, 12, 15, 20: only Q₂ = 12 is right. The answer is the option number.

``check`` builds 37 marks with this diagram; low is the smallest mark."""
PARAMS = {'low': 8}
ANSWER = 4
VARIANTS = [{'low': 10}]


def solve(low=8):
    good = [k for k, ok in enumerate((low == 10, 20 == 15, 10 == 8, 12 == 12), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)


def check(low=8):
    v = sorted([low] + [10] * 13 + [12] * 9 + [15] * 13 + [20])
    assert len(v) == 37
    q1, q2 = (v[8] + v[9]) / 2, v[18]
    good = [k for k, ok in enumerate((min(v) == 10, max(v) == 15, q1 == 8, q2 == 12), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)

