"""ข้อ 30 — (x + 7)² = 0, so x = −7.

x² + 2hx + h² = 0. ``check`` scans the integers."""

PARAMS = {'h': 7}
ANSWER = -7
VARIANTS = [{'h': 2}, {'h': -5}, {'h': 11}]


def solve(h=7):
    return -h


def check(h=7):
    roots = [x for x in range(-60, 61) if x * x + 2 * h * x + h * h == 0]
    assert len(roots) == 1
    return roots[0]
