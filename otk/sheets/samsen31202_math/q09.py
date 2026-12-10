"""ข้อ 9 — each term is twice the last plus 1: 95, 191, 383, then 767. b − a + c = 191 − 95 + 383 = 479.

The answer is b − a + c. ``check`` fits the rule from the first two steps and confirms the last term."""

PARAMS = {'first': 5, 'm': 2, 'c': 1}
ANSWER = 479
VARIANTS = [{'first': 3}, {'c': 3}, {'m': 3, 'first': 2}]


def solve(first=5, m=2, c=1):
    t = [first]
    while len(t) < 8:
        t.append(m * t[-1] + c)
    a, b, cc = t[4], t[5], t[6]
    return b - a + cc


def check(first=5, m=2, c=1):
    t = [first, m * first + c, m * (m * first + c) + c]
    mm = (t[2] - t[1]) // (t[1] - t[0])
    cc = t[1] - mm * t[0]
    while len(t) < 8:
        t.append(mm * t[-1] + cc)
    return t[5] - t[4] + t[6]
