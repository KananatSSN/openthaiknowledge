"""ข้อ 10 — 22 + 61 + 83 + 21.

``check`` adds job by job; t lists the big and small pictures."""
PARAMS = {'t': ((1, 2), (3, 1), (4, 3), (1, 1))}
ANSWER = 187
VARIANTS = [{'t': ((1, 2), (3, 1), (4, 3), (2, 1))}]


def solve(t=((1, 2), (3, 1), (4, 3), (1, 1))):
    return sum(20 * a + b for a, b in t)


def check(t=((1, 2), (3, 1), (4, 3), (1, 1))):
    return 20 * sum(a for a, _ in t) + sum(b for _, b in t)

