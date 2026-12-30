"""ข้อ 4 — 20 minutes and 15 minutes.

``check`` moves the clock; e is the 15 minutes after three."""
PARAMS = {'e': 15}
ANSWER = 35
VARIANTS = [{'e': 25}]


def solve(e=15):
    return (60 - 40) + e


def check(e=15):
    h, m, passed = 14, 40, 0
    while (h, m) != (15, e):
        m += 1
        passed += 1
        if m == 60:
            h, m = h + 1, 0
    return passed

