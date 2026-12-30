"""ข้อ 12 — Without the two cubes the heights are 1, 1, 0 / 3, 2, 1 / 3, 0, 1: front 3, 2, 1 and side 1, 3, 3. The answer is the option number.

``check`` takes the cubes away one by one; mid is the height of the left column of the middle row."""
PARAMS = {'mid': 3}
ANSWER = 2
VARIANTS = [{'mid': 2}]


def solve(mid=3):
    front, side = (3, 2, 1), (1, max(mid, 2), 3)
    return [((3, 2, 1), (1, 2, 3)), ((3, 2, 1), (1, 3, 3)), ((3, 3, 1), (1, 2, 3)), ((3, 3, 1), (1, 3, 3))].index((front, side)) + 1


def check(mid=3):
    plan = ((2, 1, 0), (mid, 3, 1), (3, 0, 1))
    cubes = {(x, r, z) for r, row in enumerate(plan) for x, h in enumerate(row) for z in range(h)} - {(0, 0, 1), (1, 1, 2)}
    front = [len({z for x, _, z in cubes if x == i}) for i in range(3)]
    side = [len({z for _, r, z in cubes if r == i}) for i in range(3)]
    return {'321123': 1, '321133': 2, '331123': 3, '331133': 4}[''.join(map(str, front + side))]

