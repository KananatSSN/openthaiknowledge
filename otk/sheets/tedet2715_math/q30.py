"""ข้อ 30 — The walls are as long as round a rectangle 11 by 9.

``check`` goes along the walls; h is the height."""
PARAMS = {'h': 2}
ANSWER = 80
VARIANTS = [{'h': 3}]


def solve(h=2):
    return 2 * (3 + 4 + 4 + 9) * h


def check(h=2):
    found = set()
    for depth in range(1, 9):                 # the depth of bedroom 3 is not given
        walls = (6, 3, 9 - 6, 4, depth, 4, 9 - depth, 11)
        found.add(sum(walls) * h)
    return found.pop() if len(found) == 1 else None
