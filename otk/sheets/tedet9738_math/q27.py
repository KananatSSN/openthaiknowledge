"""ข้อ 27 — Mathematics is the last row, B the last column and D the third.

``check`` reasons from the clues; t is the table."""
from itertools import permutations

PARAMS = {'t': [(50, 30, 20, 80, 40), (20, 70, 50, 10, 60), (30, 80, 70, 10, 20), (40, 20, 60, 50, 30), (80, 10, 10, 70, 50)]}
ANSWER = 110
VARIANTS = [{'t': [(50, 30, 20, 80, 45), (20, 70, 50, 10, 60), (30, 80, 70, 10, 20), (40, 20, 60, 50, 30), (80, 10, 10, 70, 50)]}]


def solve(t=[(50, 30, 20, 80, 40), (20, 70, 50, 10, 60), (30, 80, 70, 10, 20), (40, 20, 60, 50, 30), (80, 10, 10, 70, 50)]):
    found = set()
    for maths, science, thai in permutations((1, 3, 4)):
        for b, c, d in permutations((2, 3, 4)):
            if sum(t[science]) == 200 and t[maths][0] + t[maths][c] == 150 and t[maths][0] + t[maths][b] + t[thai][b] == 190:
                found.add(t[2][d] + t[0][b])
    assert len(found) == 1
    return found.pop()


def check(t=[(50, 30, 20, 80, 40), (20, 70, 50, 10, 60), (30, 80, 70, 10, 20), (40, 20, 60, 50, 30), (80, 10, 10, 70, 50)]):
    rest = [r for r in (1, 3, 4) if sum(t[r]) != 5 * 40]
    maths = next(r for r in rest if 150 - t[r][0] in t[r][2:])
    thai = next(r for r in rest if r != maths)
    c = t[maths].index(150 - t[maths][0])
    left = [k for k in (2, 3, 4) if k != c]
    b = next(k for k in left if t[maths][k] + t[thai][k] == 190 - t[maths][0])
    left.remove(b)
    return t[2][left[0]] + t[0][b]

