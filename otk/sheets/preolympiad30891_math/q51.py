"""ข้อ 51 — x² + 6x + 9 = (x + 3)², so −3 is the only solution.

x² + 2hx + h² = 0. ``check`` scans the integers."""

PARAMS = {'h': 3}
ANSWER = -3
VARIANTS = [{'h': -4}, {'h': 7}, {'h': 1}]


def solve(h=3):
    return -h


def check(h=3):
    roots = [x for x in range(-50, 51) if x * x + 2 * h * x + h * h == 0]
    assert len(roots) == 1
    return roots[0]
