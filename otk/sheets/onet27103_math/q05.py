"""ข้อ 5 — 69 medals = 46 people + those with two + 2 · 3, so 17 have exactly two.

``check`` tries the numbers with one and two medals."""

PARAMS = {'medals': (37, 13, 19), 'people': 46, 'three': 3}
ANSWER = 17
VARIANTS = [{'people': 50}, {'three': 5}, {'medals': (30, 20, 25), 'people': 60}]


def solve(medals=(37, 13, 19), people=46, three=3):
    return sum(medals) - people - 2 * three


def check(medals=(37, 13, 19), people=46, three=3):
    two, = [t for t in range(people + 1) if (people - t - three) + 2 * t + 3 * three == sum(medals)]
    return two
