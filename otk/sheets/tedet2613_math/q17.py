"""ข้อ 17 — School, bread shop, bank above; library, convenience store, post office below. The answer is the option number.

``check`` tries all ways to place the six; p is the place of A (row, column)."""
from itertools import permutations

PARAMS = {'p': (1, 1)}
ANSWER = 5
VARIANTS = [{'p': (0, 2)}]


def solve(p=(1, 1)):
    plan = (('school', 'bread', 'bank'), ('library', 'shop', 'post'))
    return ('library', 'bread', 'bank', 'post', 'shop').index(plan[p[0]][p[1]]) + 1


def check(p=(1, 1)):
    spots = [(r, c) for r in range(2) for c in range(3)]
    near = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
    found = set()
    for t in permutations(spots):
        school, library, bread, bank, post, shop = t
        if library == (school[0] + 1, school[1]) and bank == (bread[0], bread[1] + 1) and near(school, bread) and near(post, shop) and near(post, bank):
            found.add((library, bread, bank, post, shop).index(p) + 1 if p != school else 0)
    return found.pop() if len(found) == 1 else None

