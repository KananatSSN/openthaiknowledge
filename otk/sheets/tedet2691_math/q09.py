"""ข้อ 9 — 330 − 280 seconds.

``check`` counts seconds on a clock; t is the whole time."""
PARAMS = {'t': (5, 30)}
ANSWER = 50
VARIANTS = [{'t': (5, 45)}]


def solve(t=(5, 30)):
    return t[0] * 60 + t[1] - (4 * 60 + 40)


def check(t=(5, 30)):
    m, s, passed = 4, 40, 0
    while (m, s) != t:
        s += 1
        passed += 1
        if s == 60:
            m, s = m + 1, 0
    return passed

