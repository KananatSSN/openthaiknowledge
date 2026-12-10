"""ข้อ 25 — a 5.4 m × 6 m floor takes 18 × 10 = 180 tiles of 30 × 60 cm; at 8 a box that is 22.5, so 23 boxes.

The answer is the boxes. ``solve`` divides areas; ``check`` lays tiles in rows."""

PARAMS = {'floor': (540, 600), 'tile': (30, 60), 'per_box': 8}
ANSWER = 23
VARIANTS = [{'per_box': 10}, {'floor': (600, 600)}, {'floor': (300, 480), 'per_box': 6}]


def solve(floor=(540, 600), tile=(30, 60), per_box=8):
    import math
    n = floor[0] * floor[1] // (tile[0] * tile[1])
    return math.ceil(n / per_box)


def check(floor=(540, 600), tile=(30, 60), per_box=8):
    rows = 0
    y = 0
    while y < floor[0]:
        rows += 1
        y += tile[0]
    cols = 0
    x = 0
    while x < floor[1]:
        cols += 1
        x += tile[1]
    n = rows * cols
    return n // per_box + (n % per_box > 0)
