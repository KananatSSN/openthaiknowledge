"""ข้อ 14 — In grades 3 and 4 there are 45 boys but 50 girls. The answer is the option number.

``check`` compares the sums; g is the number of girls with grade 3."""
PARAMS = {'g': 35}
ANSWER = 4
VARIANTS = [{'g': 25}]


def solve(g=35):
    return 4 if 45 <= g + 15 else None


def check(g=35):
    boys, girls = {1: 15, 2: 40, 3: 25, 4: 20}, {1: 10, 2: 40, 3: g, 4: 15}
    sets = ((1,), (4,), (1, 2), (3, 4))
    return next((k for k, s in enumerate(sets, 1) if sum(boys[i] - girls[i] for i in s) <= 0), None)

