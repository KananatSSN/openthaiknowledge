"""ข้อ 5 — rationalise: (9 − (15 − 2x))/((x − 3)(3 + √(15 − 2x))) = 2/(3 + √(15 − 2x)) → 2/6 = 1/3.

The answer is the limit at a of (k − √(c − 2x))/(x − a) with k = √(c − 2a), which is 1/k. ``check`` evaluates near a."""

PARAMS = {'a': 3, 'c': 15}
ANSWER = 0.3333333333333333
VARIANTS = [{'a': 2, 'c': 13}, {'a': 3, 'c': 22}, {'a': -1, 'c': 23}]
TOL = 1e-6


def solve(a=3, c=15):
    import math
    k = math.isqrt(c - 2 * a)
    assert k * k == c - 2 * a
    return 1 / k


def check(a=3, c=15):
    import math
    from otk.sheets.buu73217_math._num import near
    k = math.sqrt(c - 2 * a)
    return near(lambda x: (k - math.sqrt(c - 2 * x)) / (x - a), float(a))
