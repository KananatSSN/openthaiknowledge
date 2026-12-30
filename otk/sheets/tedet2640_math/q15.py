"""ข้อ 15 — 6 + 6 + 1.

``check`` pours everything into small cups; m is the 3 small cups of a middle one."""
PARAMS = {'m': 3}
ANSWER = 13
VARIANTS = [{'m': 4}]


def solve(m=3):
    return 2 * m + 2 * m + 1


def check(m=3):
    cups = 'LMMS'
    while set(cups) != {'S'}:
        cups = cups.replace('L', 'MM').replace('M', 'S' * m)
    return len(cups)

