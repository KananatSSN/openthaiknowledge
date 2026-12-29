"""ข้อ 23 — The boxes are 25, 20, 30, 25 and 25 long, so option 3 has the largest interquartile range.

``boxes`` are the quartiles 1 and 3 read from the plots. ``check`` strikes out the smaller ones."""

PARAMS = {'boxes': ((25, 50), (30, 50), (30, 60), (35, 60), (40, 65))}
ANSWER = 3
VARIANTS = [{'boxes': ((25, 60), (30, 50), (30, 60), (35, 60), (40, 65))},
            {'boxes': ((25, 50), (30, 50), (30, 55), (35, 60), (40, 70))}, {'boxes': ((20, 30), (15, 40))}]


def solve(boxes=((25, 50), (30, 50), (30, 60), (35, 60), (40, 65))):
    lengths = [b - a for a, b in boxes]
    return lengths.index(max(lengths)) + 1


def check(boxes=((25, 50), (30, 50), (30, 60), (35, 60), (40, 65))):
    left = [i for i, (a, b) in enumerate(boxes, 1)
            if all(b - a > d - c for j, (c, d) in enumerate(boxes, 1) if j != i)]
    option, = left
    return option
