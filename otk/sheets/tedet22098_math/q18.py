"""ข้อ 18 — The angles at A and B are 64° and 80°.

``check`` adds the outer angles; a is the 116."""
PARAMS = {'a': 116}
ANSWER = 36
VARIANTS = [{'a': 110}]


def solve(a=116):
    return 180 - (180 - a) - (180 - 100)


def check(a=116):
    # outer angles a and 100 at A and B; the third completes a full turn
    return 180 - (360 - a - 100)

