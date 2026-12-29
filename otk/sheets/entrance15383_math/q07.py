"""ข้อ 7 — the other two add to 136 and differ by 16.

``check`` tries whole marks."""
PARAMS = {'range': 16, 'median': 65}
ANSWER = 76
VARIANTS = [{'range': 20}, {'median': 67}]


def solve(range=16, median=65):
    return (201 - median + range) / 2


def check(range=16, median=65):
    low = 0
    while sorted((low, median, low + range))[1] != median or low + median + low + range != 3 * 67:
        low += 1
    return low + range
