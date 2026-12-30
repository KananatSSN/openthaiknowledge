"""ข้อ 25 — The mean is (52 + p)/7: p = 4 gives 8 = the median but no mode, p = 11 gives 9 = the median, and the mode is 11.

``check`` tries p up to 100; a is the 14."""
PARAMS = {'a': 14}
ANSWER = 11
VARIANTS = [{'a': 12}]


def solve(a=14):
    found = []
    for p in (3, 7, 8, 9, 11, a):                               # only a repeated number gives a mode
        v = sorted((9, a, 11, 3, 8, 7, p))
        if sum(v) == 7 * v[3]:
            found.append(p)
    return found[0] if len(found) == 1 else tuple(found)


def check(a=14):
    found = set()
    for p in range(1, 101):
        v = [9, a, 11, 3, 8, 7, p]
        low, high = sum(x < sum(v) / 7 for x in v), sum(x > sum(v) / 7 for x in v)
        twice = {x for x in v if v.count(x) > 1}
        if twice and sum(v) / 7 in v and low <= 3 and high <= 3:
            found |= twice
    return found.pop() if len(found) == 1 else tuple(sorted(found))
