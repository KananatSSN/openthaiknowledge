"""ข้อ 10 — 8 minutes 7 seconds less 7 minutes 52 seconds.

``check`` counts the seconds up; t is the time of the second runner."""
PARAMS = {'t': (2, 8, 7)}
ANSWER = 15
VARIANTS = [{'t': (2, 9, 4)}]


def solve(t=(2, 8, 7)):
    return 3600 * (t[0] - 2) + 60 * (t[1] - 7) + t[2] - 52


def check(t=(2, 8, 7)):
    h, m, s, passed = 2, 7, 52, 0
    while (h, m, s) != t:
        s += 1
        passed += 1
        if s == 60:
            m, s = m + 1, 0
        if m == 60:
            h, m = h + 1, 0
    return passed

