"""ข้อ 30 — 13 walks of 9 sides.

``check`` builds the walks from B backwards step by step; n is the 9 sides."""
PARAMS = {'n': 9}
ANSWER = 13
VARIANTS = [{'n': 7}]


SQUARES = ((0, 0), (1, 0), (2, 0), (0, 1), (2, 1))
SIDES = sorted({side for x, y in SQUARES for side in (
    ((x, y), (x + 1, y)), ((x, y + 1), (x + 1, y + 1)), ((x, y), (x, y + 1)), ((x + 1, y), (x + 1, y + 1)))})


def solve(n=9):
    def go(at, used, left):
        if left == 0:
            return at == (3, 2)
        return sum(go(b if at == a else a, used | {(a, b)}, left - 1) for a, b in SIDES if at in (a, b) and (a, b) not in used)
    return go((0, 0), frozenset(), n)


def check(n=9):
    walks = {((3, 2), 0): 1}
    for _ in range(n):
        new = {}
        for (at, used), ways in walks.items():
            for i, side in enumerate(SIDES):
                if at in side and not used >> i & 1:
                    key = (side[side[0] == at], used | 1 << i)
                    new[key] = new.get(key, 0) + ways
        walks = new
    return sum(ways for (at, _), ways in walks.items() if at == (0, 0))
