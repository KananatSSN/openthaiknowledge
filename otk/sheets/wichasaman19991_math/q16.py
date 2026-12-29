"""ข้อ 16 — The 10th and 11th of the 20 values are both 30, so the median is 30, and it occurs on 2 days.

``rows`` maps each stem to its leaves. ``check`` finds the median by counting values on each side."""
from statistics import median

PARAMS = {'rows': ((2, '158889999'), (3, '00111788'), (4, '044'))}
ANSWER = 2
VARIANTS = [{'rows': ((1, '223'), (2, '55567'), (3, '1'))}, {'rows': ((5, '0011'), (6, '1112'))},
            {'rows': ((2, '4444'), (3, '009'))}]


def solve(rows=PARAMS['rows']):
    data = [10 * stem + int(leaf) for stem, leaves in rows for leaf in leaves]
    return data.count(median(data))


def check(rows=PARAMS['rows']):
    data = [10 * stem + int(leaf) for stem, leaves in rows for leaf in leaves]
    n = len(data)
    for v in set(data):                          # a repeated middle value has at most half on each side
        below, above = sum(x < v for x in data), sum(x > v for x in data)
        if 2 * below < n and 2 * above < n:
            return data.count(v)
    return 0
