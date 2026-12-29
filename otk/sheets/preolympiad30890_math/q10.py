"""ข้อ 10 — (5k − 15)/(6k − 15) = 4/5 gives k = 15, so 75 + 90 = 165 kg.

Now 5 : 6, ``years`` ago 4 : 5, each gaining ``gain`` kg a year. ``check`` searches whole weights."""

PARAMS = {'years': 5, 'gain': 3}
ANSWER = 165
VARIANTS = [{'gain': 2}, {'years': 4}, {'years': 7, 'gain': 1}]


def solve(years=5, gain=3):
    # 5(5k − g) = 4(6k − g) gives k = g
    return 11 * years * gain


def check(years=5, gain=3):
    g = years * gain
    return next(m + 6 * m // 5 for m in range(5, 1000, 5) if m > g and 5 * (m - g) == 4 * (6 * m // 5 - g))
