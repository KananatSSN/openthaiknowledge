"""ข้อ 29 — Of 40 students the groups are A 8, B 10, O 16 and AB 6; the girls are 2 + 6 + 3 + O = 23, so O = 12.

Chart values: percentages A 20, B 25, O 40, the rest AB. ``check`` tries every number of girls in group O."""

PARAMS = {'boys': 17, 'girls': 23, 'boysA': 6, 'girlsB': 6}
ANSWER = 12
VARIANTS = [{'boysA': 5}, {'girlsB': 4}, {'boys': 20, 'girls': 20, 'boysA': 3}]


def solve(boys=17, girls=23, boysA=6, girlsB=6):
    n = boys + girls
    girlsA, girlsAB = n * 20 // 100 - boysA, n * 15 // 200
    return girls - girlsA - girlsB - girlsAB


def check(boys=17, girls=23, boysA=6, girlsB=6):
    n = boys + girls
    A, B, group_o = (n * pct // 100 for pct in (20, 25, 40))
    AB = n - A - B - group_o
    fits = [o for o in range(group_o + 1)
            if boysA + (B - girlsB) + (group_o - o) + AB / 2 == boys and (A - boysA) + girlsB + o + AB / 2 == girls]
    assert len(fits) == 1
    return fits[0]
