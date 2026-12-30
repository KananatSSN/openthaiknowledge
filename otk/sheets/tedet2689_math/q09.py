"""ข้อ 9 — 4 single ones, 3 of two and one of three.

``check`` tests every rectangle of the grid; c lists the squares by row and column."""
PARAMS = {'c': ((0, 0), (0, 1), (0, 2), (1, 2))}
ANSWER = 8
VARIANTS = [{'c': ((0, 0), (0, 1), (0, 2), (1, 2), (1, 1))}]


def solve(c=((0, 0), (0, 1), (0, 2), (1, 2))):
    count = 0
    for r in range(2):
        for s in range(r, 2):
            for a in range(3):
                for b in range(a, 3):
                    count += all((i, j) in c for i in range(r, s + 1) for j in range(a, b + 1))
    return count


def check(c=((0, 0), (0, 1), (0, 2), (1, 2))):
    found = {frozenset([x]) for x in c}
    grown = found
    while grown:
        new = set()
        for part in grown:
            rows, cols = {r for r, _ in part}, {k for _, k in part}
            for dr, dc in ((1, 0), (0, 1)):
                more = part | {(r + dr, k + dc) for r, k in part}
                if more <= set(c) and len(more) == (len(rows) + dr) * (len(cols) + dc):
                    new.add(frozenset(more))
        grown = new
        found = found | new
    return len(found)

