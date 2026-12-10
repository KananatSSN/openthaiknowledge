"""ข้อ 18 — in ป.5/3 there are 27 boys and 18 girls, so 9 more boys (option 1).

The answer is the boys minus the girls. ``check`` counts up from the girls to the boys."""

PARAMS = {'boys': 27, 'girls': 18}
ANSWER = 9
VARIANTS = [{'boys': 30}, {'girls': 20}, {'boys': 25, 'girls': 11}]


def solve(boys=27, girls=18):
    return boys - girls


def check(boys=27, girls=18):
    return len(range(girls, boys))
