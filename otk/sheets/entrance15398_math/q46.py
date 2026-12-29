"""ข้อ 46 — mean 70 > median 60 > mode 40: skewed to the right. The sums in 1 and 2 are least about the median and the mean.

``check`` writes out 100 such marks."""
PARAMS = {'mirror': False}                      # every mark x turned into 100 − x
ANSWER = '3'
VARIANTS = [{'mirror': True}]


def solve(mirror=False):
    if mirror:                                  # mean 30, median 40, mode 60
        return '2'
    return '3'


def check(mirror=False):
    x = [40] * 20 + list(range(41, 60)) + list(range(41, 51)) + [60, 60] + list(range(91, 101)) * 4 + [95] * 9
    want = (70, 40, 60)
    if mirror:
        x, want = [100 - v for v in x], (30, 60, 40)
    x.sort()
    m = sum(x) / 100
    mode, median = max(set(x), key=x.count), (x[49] + x[50]) / 2
    if (len(x), m, mode, median) != (100,) + want:
        return None
    t = (sum(abs(v - 60) for v in x) > sum(abs(v - 70) for v in x), sum((v - 70) ** 2 for v in x) > sum((v - 40) ** 2 for v in x),
         mode < median < m, sum(v >= 60 for v in x) == 60)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
