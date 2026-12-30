"""ข้อ 14 — The first row is 3, 4, 2, so the second is 4, 5, 3.

``check`` tries all fillings; r and c list the numbers left and right of the rows and above and below the columns."""
from itertools import product

PARAMS = {'r': ((1, 5), (2, 6)), 'c': ((2, 5), (3, 6), (1, 4))}
ANSWER = 5
VARIANTS = [{'r': ((2, 6), (3, 7)), 'c': ((3, 6), (4, 7), (2, 5))}]


def solve(r=((1, 5), (2, 6)), c=((2, 5), (3, 6), (1, 4))):
    found = set()
    cells = [range(max(r[i][0], c[j][0]) + 1, min(r[i][1], c[j][1])) for i in range(2) for j in range(3)]
    for t in product(*cells):
        if len(set(t[:3])) == 3 == len(set(t[3:])) and all(t[j] != t[j + 3] for j in range(3)):
            found.add(t[4])
    return found.pop() if len(found) == 1 else None


def check(r=((1, 5), (2, 6)), c=((2, 5), (3, 6), (1, 4))):
    may = {(i, j): {v for v in range(10) if r[i][0] < v < r[i][1] and c[j][0] < v < c[j][1]} for i in range(2) for j in range(3)}
    for _ in range(9):
        for (i, j), values in may.items():
            if len(values) == 1:
                for (k, m), other in may.items():
                    if (k, m) != (i, j) and (k == i or m == j):
                        may[k, m] = other - values
        for i in range(2):
            for v in range(10):
                homes = [j for j in range(3) if v in may[i, j]]
                if len(homes) == 1 and len(set().union(*(may[i, j] for j in range(3)))) == 3:
                    may[i, homes[0]] = {v}
    middle = may[1, 1]
    return min(middle) if len(middle) == 1 else None

