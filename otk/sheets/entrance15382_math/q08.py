"""ข้อ 8 — 864,000 is 120% of 720,000.

``check`` works with the average for each worker."""
PARAMS = {'more': 144000}
ANSWER = 120
VARIANTS = [{'more': 72000}, {'more': 36000}]


def solve(more=144000):
    return 100 * (120 * 6000 + more) / (120 * 6000)


def check(more=144000):
    return 100 * (6000 + more / 120) / 6000
