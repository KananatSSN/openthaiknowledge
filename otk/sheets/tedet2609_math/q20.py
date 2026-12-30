"""ข้อ 20 — 33 credits need 7 trees.

``check`` plants tree by tree; e is the 33 credits."""
PARAMS = {'e': 33}
ANSWER = 7
VARIANTS = [{'e': 41}]


def solve(e=33):
    return -(-e // 5)


def check(e=33):
    trees = 0
    while 50 + 5 * trees < 50 + e:
        trees += 1
    return trees

