"""ข้อ 43 — 45, 45, then 47 (median 46) and 51 (range 6). The mean is 47 and the variance (4 + 4 + 0 + 16)/4 = 6.

``mode``, ``median`` and ``spread`` are the three values. ``check`` tries the weights."""
from fractions import Fraction

PARAMS = {'mode': 45, 'median': 46, 'spread': 6}
ANSWER = 6
VARIANTS = [{'spread': 10}, {'median': 47}, {'mode': 40, 'median': 43, 'spread': 9}]


def solve(mode, median, spread):
    d = (0, 0, 2 * (median - mode), spread)
    m = Fraction(sum(d), 4)
    return sum((v - m) ** 2 for v in d) / 4


def check(mode, median, spread):
    out = []
    for a in range(mode + 1, mode + 30):
        for b in range(a, mode + 30):
            w = (mode, mode, a, b)
            if w[1] + w[2] == 2 * median and b - mode == spread:
                out.append(Fraction(sum(v * v for v in w), 4) - Fraction(sum(w), 4) ** 2)
    return out[0] if len(out) == 1 else None
