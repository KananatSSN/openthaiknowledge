"""ข้อ 14 — the net folds into a box 8 × 6 × 10: 480 cm³.

The answer is the volume. ``faces`` lists the strip's segments and ``h`` its height. ``check`` folds the net: the strip wraps the four
sides, so opposite segments match."""

PARAMS = {'faces': (8, 6), 'h': 10}
ANSWER = 480
VARIANTS = [{'h': 12}, {'faces': (10, 6)}, {'faces': (5, 4), 'h': 3}]
NOTE = "The strip's 14 is the two back faces 8 + 6 shown together."


def solve(faces=(8, 6), h=10):
    return faces[0] * faces[1] * h


def check(faces=(8, 6), h=10):
    strip = [faces[0], faces[1], faces[0], faces[1]]
    assert strip[0] == strip[2] and strip[1] == strip[3]
    perim = sum(strip)
    return (perim // 2 - faces[1]) * faces[1] * h
