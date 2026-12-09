"""ข้อ 17 — the stepped pyramid holds 13 + 5 + 1 = 19 cubes, so 125 − 19 = 106 more fill the 5 × 5 × 5 box.

The answer is the number of cubes to add. ``layers`` are the diamond radii of the pyramid's layers (13 = radius 2, 5 = radius 1,
1 = radius 0). ``check`` builds the layers cell by cell."""

PARAMS = {'box': 5, 'layers': (2, 1, 0)}
ANSWER = 106
VARIANTS = [{'box': 6}, {'layers': (3, 2, 1, 0)}, {'layers': (1, 0)}]
NOTE = 'The pyramid is read from the figure as layers of 13, 5 and 1 cubes.'


def solve(box=5, layers=(2, 1, 0)):
    return box ** 3 - sum(2 * r * r + 2 * r + 1 for r in layers)


def check(box=5, layers=(2, 1, 0)):
    return box ** 3 - sum(1 for r in layers for x in range(-r, r + 1) for y in range(-r, r + 1) if abs(x) + abs(y) <= r)
