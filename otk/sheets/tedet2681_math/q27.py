"""ข้อ 27 — The clocks are 520 minutes apart and come 2 minutes closer every minute.

``check`` runs both clocks; m is the time shown at noon in minutes."""
PARAMS = {'m': 520}
ANSWER = 260
VARIANTS = [{'m': 560}]


def solve(m=520):
    return m // 2


def check(m=520):
    right, wrong, passed = 0, m, 0             # both on a dial of 720 minutes
    while right != wrong:
        right, wrong, passed = (right + 1) % 720, (wrong - 1) % 720, passed + 1
    return passed

