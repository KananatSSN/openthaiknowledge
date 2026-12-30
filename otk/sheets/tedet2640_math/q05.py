"""ข้อ 5 — From 8:00 to 14:30.

``check`` moves the clock minute by minute; e is the end as hour and minute."""
PARAMS = {'e': (2, 30)}
ANSWER = 390
VARIANTS = [{'e': (3, 15)}]


def solve(e=(2, 30)):
    return (12 + e[0] - 8) * 60 + e[1]


def check(e=(2, 30)):
    h, m, passed = 8, 0, 0
    while (h, m) != (12 + e[0], e[1]):
        m += 1
        passed += 1
        if m == 60:
            h, m = h + 1, 0
    return passed

