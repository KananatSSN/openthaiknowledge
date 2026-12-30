"""ข้อ 3 — 6 triangles and 2 quadrilaterals.

``check`` cuts the regions one after the other; d is the number of slanted cuts of the upper right part."""
PARAMS = {'d': 2}
ANSWER = 4
VARIANTS = [{'d': 1}]


def solve(d=2):
    triangles = 2 * d + 2
    quads = 2
    return triangles - quads


def check(d=2):
    sheets = [3 if d else 4] * (2 * d if d else 1)   # the upper right part
    sheets.append(4)                                # the upper left part
    sheets.append(3)                                # above the long slanted cut
    sheets += [3, 4]                                # the upright cut under it
    return sum(1 if s == 3 else -1 for s in sheets)

