"""ข้อ 17 — 42 children and 23 girls.

``check`` counts the boys in front and behind; a is the place 24."""
PARAMS = {'a': 24}
ANSWER = 19
VARIANTS = [{'a': 28}]


def solve(a=24):
    return (a + 19 - 1) - (11 + 13 - 1)


def check(a=24):
    front = (a - 1) - (11 - 1)
    behind = (19 - 1) - (13 - 1)
    return front + behind

