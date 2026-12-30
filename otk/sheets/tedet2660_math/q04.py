"""ข้อ 4 — 702 is 2 away and 692 is 8 away.

``check`` counts on past the number; t is the 700."""
PARAMS = {'t': 700}
ANSWER = 702
VARIANTS = [{'t': 745}]


def solve(t=700):
    return min(range(622, 1000, 10), key=lambda v: abs(v - t))


def check(t=700):
    v = 622
    while v + 10 <= t:
        v += 10
    return v if t - v < v + 10 - t else v + 10

