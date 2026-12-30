"""ข้อ 4 — AB is a side of two squares (area 16) and a diagonal of one (area 8): three squares, so statements 1 and 2 are right.

The answer is the option letter; ``check`` searches the squares with corners on a grid; big is the area in statement 1."""
PARAMS = {'big': 16}
ANSWER = 'A'
VARIANTS = [{'big': 20}]


def letter(good):
    return {(1, 2): 'A', (1, 3): 'B', (2, 3): 'C', (1, 2, 3): 'E'}.get(good, 'D')


def solve(big=16):
    areas = [16, 16, 8]
    return letter(tuple(n for n, ok in ((1, max(areas) == big), (2, min(areas) == 8), (3, len(areas) == 4)) if ok))


def check(big=16):
    # all squares P, P + v, P + v + w, P + w with w = v turned by 90°, corners at whole points
    a, b, found = (0, 0), (4, 0), {}
    for px in range(-8, 9):
        for py in range(-8, 9):
            for vx in range(-6, 7):
                for vy in range(-6, 7):
                    c = frozenset(((px, py), (px + vx, py + vy), (px + vx - vy, py + vy + vx), (px - vy, py + vx)))
                    if (vx or vy) and a in c and b in c:
                        found[c] = vx * vx + vy * vy
    return letter(tuple(n for n, ok in ((1, max(found.values()) == big), (2, min(found.values()) == 8), (3, len(found) == 4)) if ok))

