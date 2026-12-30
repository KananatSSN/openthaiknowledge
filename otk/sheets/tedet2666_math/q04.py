"""ข้อ 4 — 45 trees take up only 990 kg.

``check`` plants tree by tree; c is the amount for one tree."""
PARAMS = {'c': 22}
ANSWER = 46
VARIANTS = [{'c': 23}]


def solve(c=22):
    return -(-1000 // c)


def check(c=22):
    trees = 0
    while trees * c < 1000:
        trees += 1
    return trees

