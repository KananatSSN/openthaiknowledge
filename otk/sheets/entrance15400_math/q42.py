"""ข้อ 42 — The 10,000 rai give the two groups 6,000, shared by 80 + 20 people.

``check`` writes out the land of each person."""
PARAMS = {'groups': (0, 3)}
ANSWER = 60
VARIANTS = [{'groups': (0, 1)}]
_PEOPLE, _LAND = (40, 30, 20, 10), (50, 20, 20, 10)


def solve(groups=(0, 3)):
    return 50 * sum(_LAND[g] for g in groups) / sum(_PEOPLE[g] for g in groups)


def check(groups=(0, 3)):
    each = []
    for g in groups:
        n = 200 * _PEOPLE[g] // 100
        each += [200 * 50 * _LAND[g] / 100 / n] * n
    return sum(each) / len(each)
