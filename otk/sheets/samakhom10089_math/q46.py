"""ข้อ 46 — (4) 9240/60 = 154 cm is right; an open class spoils the mean, not the median; right skew has mode < median < mean; (3) is 99.5%.

``check`` tests each statement on data; m is the mean stated in (4)."""
from math import erf, sqrt

PARAMS = {'m': 154}
ANSWER = '4'
VARIANTS = [{'m': 155}]


def solve(m=154):
    return '4' if 15 * 160 + 20 * 152 + 10 * 155 + 15 * 150 == 60 * m else 'ไม่มี'


def check(m=154):
    # classes 0–9, 10–19 and "20 or more": two data sets with the same table
    sets = [sorted([5] * 3 + [15] * 9 + [top] * 2) for top in (25, 90)]
    means = {sum(d) / len(d) for d in sets}
    medians = {(d[6] + d[7]) / 2 for d in sets}
    one = len(means) == 1 and len(medians) > 1
    skew = [1] * 10 + [2] * 6 + [3] * 3 + [9, 12]
    mean, median, mode = sum(skew) / len(skew), sorted(skew)[len(skew) // 2], max(set(skew), key=skew.count)
    two = mean < median < mode
    three = round(50 * (1 + erf((903 - 800) / 40 / sqrt(2))), 1) == 99.0
    people = [160] * 15 + [152] * 20 + [155] * 10 + [150] * 15
    four = sum(people) / len(people) == m
    return ', '.join(k for k, ok in zip('1234', (one, two, three, four)) if ok) or 'ไม่มี'
