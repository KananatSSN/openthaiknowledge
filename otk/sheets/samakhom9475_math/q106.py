"""ข้อ 106 — Pork + vegetarian = 29, beef + vegetarian = 35, pork + beef = 40: 12 vegetarians of 52, 3/13.

``check`` searches the numbers; p is the number who do not choose pork."""
PARAMS = {'p': 35}
ANSWER = 3 / 13
VARIANTS = [{'p': 37}]


def solve(p=35):
    c = (29 + p - 40) / 2
    return c / (40 + c)


def check(p=35):
    found = [(c, a + b + c) for a in range(41) for b in [40 - a] for c in range(60) if a + c == 29 and b + c == p]
    assert len(found) == 1
    return found[0][0] / found[0][1]
