"""ข้อ 2.9 — the black squares are those sharing an edge with the white set; a diamond of radius 3 holds 25 white squares with 16
black around it, the most for 16.

The answer is the most white squares. ``black`` is a multiple of 4. ``solve`` uses the diamond (2r² + 2r + 1 cells, 4(r + 1) around);
``check`` searches every grid octagon (cells cut out by bounds on x, y, x + y and x − y) and counts its edge neighbours."""

PARAMS = {'black': 16}
ANSWER = 25
VARIANTS = [{'black': 8}, {'black': 12}, {'black': 20}]
NOTE = 'The octagon family contains the diamonds and the rectangles, the known best shapes for this vertex boundary.'


def solve(black=16):
    assert black % 4 == 0
    r = black // 4 - 1
    return 2 * r * r + 2 * r + 1


def check(black=16):
    best = 0
    R = black // 2
    for w in range(1, R + 1):
        for h in range(1, R + 1):
            for c1 in range(0, min(w, h)):
                for c2 in range(0, min(w, h)):
                    for c3 in range(0, min(w, h)):
                        for c4 in range(0, min(w, h)):
                            cells = {(x, y) for x in range(w) for y in range(h)
                                     if x + y >= c1 and (w - 1 - x) + y >= c2 and x + (h - 1 - y) >= c3 and (w - 1 - x) + (h - 1 - y) >= c4}
                            if len(cells) <= best:
                                continue
                            nb = {(x + dx, y + dy) for x, y in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} - cells
                            if len(nb) <= black:
                                best = len(cells)
    return best
