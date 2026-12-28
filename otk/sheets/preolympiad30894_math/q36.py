"""ข้อ 36 — 60% of 1250 is 750.

``check`` takes the boys away."""

PARAMS = {'total': 1250, 'percent': 40}
ANSWER = 750
VARIANTS = [{'percent': 52}, {'total': 800}, {'total': 450, 'percent': 30}]


def solve(total=1250, percent=40):
    return total * (100 - percent) / 100


def check(total=1250, percent=40):
    boys = next(b for b in range(total + 1) if 100 * b == percent * total)
    return total - boys
