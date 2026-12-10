"""ข้อ 7 — in a 4 × 5 block facing the pole, someone with people on every side, more on the left than the right and fewer behind than in front, stands in row 3, column 4: position 14.

Positions are numbered row by row from the front (1–5, 6–10, …); a pupil's left is the lower column numbers. The answer is the only position that fits. ``check`` counts the people around every position."""

PARAMS = {'rows': 4, 'cols': 5}
ANSWER = 14
VARIANTS = [{'cols': 4}, {'rows': 5, 'cols': 4}, {'rows': 5}]


def solve(rows=4, cols=5):
    hits = []
    for r in range(rows):
        for c in range(cols):
            left, right, front, back = c, cols - 1 - c, r, rows - 1 - r
            if min(left, right, front, back) > 0 and left > right and back < front:
                hits.append(r * cols + c + 1)
    return hits[0] if len(hits) == 1 else None


def check(rows=4, cols=5):
    hits = []
    for p in range(1, rows * cols + 1):
        r, c = divmod(p - 1, cols)
        sides = {"left": sum(1 for q in range(cols) if q < c), "right": sum(1 for q in range(cols) if q > c),
                 "front": sum(1 for q in range(rows) if q < r), "back": sum(1 for q in range(rows) if q > r)}
        if all(sides.values()) and sides["left"] > sides["right"] and sides["back"] < sides["front"]:
            hits.append(p)
    return hits[0] if len(hits) == 1 else None
