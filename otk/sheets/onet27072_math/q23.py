"""ข้อ 23 — With parallels through C and D: 70° − 30° = 40°, and x = 40° + (180° − y), so x + y = 220°.

``check`` adds the angles of the hexagon; b is the 30."""
PARAMS = {'b': 30}
ANSWER = 220
VARIANTS = [{'b': 25}]


def solve(b=30):
    return 180 + 70 - b


def check(b=30):
    # in the hexagon the inner angle at C is 360° − 70°; A and F together make 180°
    return (6 - 2) * 180 - 180 - b - (360 - 70)

