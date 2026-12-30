"""ข้อ 12 — From the right the front row shows 1 cube and the back row 2 cubes on each level: option 1. From above it would be 2, 2 and 1. The answer is the option number.

``check`` counts the cubes along each line of sight; back is the height of the back row."""
PARAMS = {'back': 2}
ANSWER = 1
VARIANTS = [{'back': 1}]


def solve(back=2):
    return 1 if back == 2 else 'ไม่มี'


def check(back=2):
    cubes = {(x, 1, z) for x in (0, 1) for z in range(back)} | {(0, 0, 0)}
    side, top = {}, {}
    for x, y, z in cubes:                                       # y = 1 is the back row
        side[y, z] = side.get((y, z), 0) + 1
        top[x, y] = top.get((x, y), 0) + 1
    options = {1: (side, {(1, 1): 2, (0, 0): 1, (1, 0): 2}), 2: (side, {(0, 1): 2, (1, 1): 2, (0, 0): 1}),
               3: (top, {(0, 1): 2, (1, 1): 1, (0, 0): 2}), 4: (top, {(1, 1): 2, (0, 0): 1, (1, 0): 2})}
    return next((k for k, (a, b) in options.items() if a == b), 'ไม่มี')

