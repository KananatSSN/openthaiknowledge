"""ข้อ 25 — 31 stands four times; the median is (25 + 27)/2 = 26.

``check`` tests the statements."""
PARAMS = {'last': 40}
ANSWER = 2
VARIANTS = [{'last': 25}]                       # the median becomes 25; the mode stays 31


def data(last):
    return [7, 7, 8, 9, 11, 15, 17, 22, 23, 23, 23, 25, 27, 27, 27, 28, 31, 31, 31, 31, 36, 37, 39, last]


def solve(last=40):
    d = sorted(data(last))
    true = {1: max(set(d), key=d.count) == 40, 2: max(set(d), key=d.count) == 31}
    for i, m in ((3, 27), (4, 25), (5, 23)):
        true[i] = (d[11] + d[12]) / 2 == m
    good = [i for i in true if true[i]]
    return good[0] if len(good) == 1 else good


def check(last=40):
    d = data(last)
    modes = [x for x in set(d) if all(d.count(x) >= d.count(y) for y in d)]
    low = sorted(d)[:12][-1]
    high = sorted(d, reverse=True)[:12][-1]
    good = [i for i, v in enumerate((modes == [40], modes == [31], low + high == 54, low + high == 50, low + high == 46), 1) if v]
    return good[0] if len(good) == 1 else good
