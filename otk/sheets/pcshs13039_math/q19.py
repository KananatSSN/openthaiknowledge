"""ข้อ 2.4 — cutting a cube of side a + b at a and b along each axis gives 2³ = 8 boxes of 4 kinds (a³, a²b, ab², b³): xy = 32.

The answer is x·y. ``n`` is the power. ``check`` lists every box as a choice of a or b on each axis."""

PARAMS = {'n': 3}
ANSWER = 32
VARIANTS = [{'n': 2}, {'n': 4}, {'n': 5}]
NOTE = "The stem's 'x kinds and y pieces' line is partly illegible; the value asked is read as the product xy."


def solve(n=3):
    return (n + 1) * 2 ** n


def check(n=3):
    from itertools import product
    boxes = list(product("ab", repeat=n))
    kinds = {tuple(sorted(b)) for b in boxes}
    return len(kinds) * len(boxes)
