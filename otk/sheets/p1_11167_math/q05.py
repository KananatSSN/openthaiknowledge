"""ข้อ 5 — 6 thousand-baht notes and 25 hundred-baht notes make 6,000 + 2,500 = 8,500 baht.

The money is a list of (face value, count). The answer is the total. ``check`` counts note by note."""

PARAMS = {'money': [(1000, 6), (100, 25)]}
ANSWER = 8500
VARIANTS = [{'money': [(1000, 6), (100, 15)]}, {'money': [(1000, 2), (500, 3)]}, {'money': [(100, 7), (20, 9)]}]


def solve(money=[(1000, 6), (100, 25)]):
    return sum(v * k for v, k in money)


def check(money=[(1000, 6), (100, 25)]):
    t = 0
    for v, k in money:
        for _ in range(k):
            t += v
    return t
