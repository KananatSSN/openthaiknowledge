"""ข้อ 9 — White boxes stand where the three numbers of the place have an odd sum.

``check`` paints the boxes one after another; h lists the heights in the rows from the back."""
PARAMS = {'h': [(3, 2, 1, 1), (1, 1, 1), (1,), (1,)]}
ANSWER = 6
VARIANTS = [{'h': [(3, 2, 1, 1), (2, 1, 1), (1, 1), (1,)]}]


def solve(h=[(3, 2, 1, 1), (1, 1, 1), (1,), (1,)]):
    top = h[0][0] - 1
    return sum((x + y + z - top) % 2 for y, row in enumerate(h) for x, n in enumerate(row) for z in range(n))


def check(h=[(3, 2, 1, 1), (1, 1, 1), (1,), (1,)]):
    boxes = {(x, y, z) for y, row in enumerate(h) for x, n in enumerate(row) for z in range(n)}
    colour, todo = {}, [((0, 0, h[0][0] - 1), 'black')]
    while todo:
        (x, y, z), c = todo.pop()
        if (x, y, z) not in boxes:
            continue
        if (x, y, z) in colour:
            assert colour[x, y, z] == c
            continue
        colour[x, y, z] = c
        other = 'white' if c == 'black' else 'black'
        todo += [((x + a, y + b, z + d), other) for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    assert len(colour) == len(boxes)
    return list(colour.values()).count('white')

