"""ข้อ 18 — The open corner gives four triangles, the corner on the fold two.

``check`` unfolds the sheet cell by cell; f is the number of folds (with one fold both corners are open)."""
PARAMS = {'f': 2}
ANSWER = 6
VARIANTS = [{'f': 1}]


def solve(f=2):
    layers = 2 ** f
    return layers + (layers // 2 if f == 2 else layers)


def check(f=2):
    w = 18                                       # the folded sheet; the cuts leave the bottom edge in its middle
    wide = 2 * w if f == 2 else w
    start = {}
    for x in range(1, wide, 2):
        for y in range(1, 2 * w, 2):
            a = min(x, wide - x) if f == 2 else x
            b = min(y, 2 * w - y)
            start[x, y] = 'left' if a + b < w // 2 else 'right' if w - a + b < w // 2 else 'rest'
    n, left = 0, dict(start)
    while left:
        cell, kind = left.popitem()
        n += kind != 'rest'
        todo = [cell]
        while todo:
            x, y = todo.pop()
            for p in ((x + 2, y), (x - 2, y), (x, y + 2), (x, y - 2)):
                if left.get(p) == kind:
                    del left[p]
                    todo.append(p)
    return n

