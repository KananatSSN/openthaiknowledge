"""ข้อ 18 — 64.5 needs 10 right and 3 blanks, 13 questions: impossible. The others are 11 + 1, 11 + 0, 10 + 2 and 10 + 1.

``check`` lists all results; q is the number of questions."""
PARAMS = {'q': 12}
ANSWER = (64.5,)
VARIANTS = [{'q': 11}]


def solve(q=12):
    out = []
    for s in (67.5, 66, 64.5, 63, 61.5):
        right = int(s // 6)
        if right + (s - 6 * right) / 1.5 > q:
            out.append(s)
    return tuple(out)


def check(q=12):
    scores = {6 * r + 1.5 * b for r in range(q + 1) for b in range(q + 1 - r)}
    return tuple(s for s in (67.5, 66, 64.5, 63, 61.5) if s not in scores)
