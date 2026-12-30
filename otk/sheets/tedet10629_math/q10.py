"""ข้อ 10 — 30 + 70, 50 + 50 and 20 + 80.

``check`` looks for the partner; p lists the prices."""
PARAMS = {'p': (30, 50, 70, 20, 80, 40)}
ANSWER = 3
VARIANTS = [{'p': (30, 50, 70, 20, 90, 40)}]


def solve(p=(30, 50, 70, 20, 80, 40)):
    return sum(p[a] + p[b] == 100 for a in range(6) for b in range(a, 6))


def check(p=(30, 50, 70, 20, 80, 40)):
    return sum(x <= 100 - x and 100 - x in p for x in p)

