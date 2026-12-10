"""ข้อ 23 — at 1 cm : 2 m, 2 cm and 3 cm are 4 m by 6 m (option 4).

The answer is (width, length) in metres. ``check`` converts through centimetres."""

PARAMS = {'map': (2, 3), 'scale': 2}
ANSWER = (4, 6)
VARIANTS = [{'scale': 3}, {'map': (5, 7)}, {'map': (1, 4), 'scale': 5}]


def solve(map=(2, 3), scale=2):
    return (map[0] * scale, map[1] * scale)


def check(map=(2, 3), scale=2):
    cm = [m * scale * 100 for m in map]
    return tuple(c // 100 for c in cm)
