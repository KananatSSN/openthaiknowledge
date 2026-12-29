"""ข้อ 34 — the median is 5 and the mean 8; Σ(x − 8)² = 500 − 20 · 9 = 320, so s = 4 and the coefficient is 50%.

``check`` builds data with this median, mean and sum."""
from math import sqrt

PARAMS = {'mean': 8, 'total': 500}
ANSWER = '4'
VARIANTS = [{'total': 680}, {'mean': 4, 'total': 520}]


def _pick(mean, median, total, s):
    truth = (mean < median, abs(total - 100) < 1e-9, abs(s - 5) < 1e-9, abs(s / mean - 0.5) < 1e-9)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'


def solve(mean=8, total=500):
    return _pick(mean, 5, 20 * mean, sqrt(total / 20 - (mean - 5) ** 2))


def check(mean=8, total=500):
    # ten values 5 − u or 5 and ten 5 + v: the middle two are 5, the rest set mean and spread
    need, squares = 20 * (mean - 5), total      # sums of d = x − 5 and of d²
    for low in range(0, 200):
        u = low / 10
        up = (need + 9 * u) / 9                 # nine at −u, two at 0, nine at up ± w
        w2 = (squares - 9 * u * u) / 9 - up * up
        if up >= 0 and 0 <= w2 * 9 / 8 <= up * up:
            w = sqrt(w2 * 9 / 8)
            d = [-u] * 9 + [0, 0, up] + [up + w] * 4 + [up - w] * 4
            break
    data = sorted(5 + x for x in d)
    m = sum(data) / 20
    assert abs(sum((x - 5) ** 2 for x in data) - total) < 1e-6
    return _pick(round(m, 9), (data[9] + data[10]) / 2, sum(data), sqrt(sum((x - m) ** 2 for x in data) / 20))
