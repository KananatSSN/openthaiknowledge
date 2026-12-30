"""ข้อ 24 — The girls are the smaller ones up to a height shared with a boy. Sharing 154 leaves no two girls of equal height, so 157 is shared:
the boys are 157, 158 and 159.

``check`` tries all ways to choose the boys; top are the heights above 157."""
from itertools import product

PARAMS = {'top': (158, 159)}
ANSWER = 3
VARIANTS = [{'top': (158, 159, 160)}]


def solve(top=(158, 159)):
    return 1 + len(top)


def check(top=(158, 159)):
    heights = (153, 154, 154, 155, 156, 157, 157, *top)
    found = set()
    for who in product((0, 1), repeat=len(heights)):
        boys = [h for h, w in zip(heights, who) if w]
        girls = [h for h, w in zip(heights, who) if not w]
        if boys and girls and max(girls) <= min(boys) and set(girls) & set(boys) and len(set(girls)) < len(girls):
            found.add(len(boys))
    assert len(found) == 1
    return found.pop()
