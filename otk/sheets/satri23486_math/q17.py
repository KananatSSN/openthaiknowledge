"""ข้อ 17 — in Pascal's triangle a follows 9 in row 9 (36), b follows 10, 45 in row 10 (120) and c precedes 165 in row 11 (55): 211.

The answer is a + b + c. ``check`` builds the rows by addition."""

PARAMS = {'rows': (9, 10, 11)}
ANSWER = 211
VARIANTS = [{'rows': (8, 10, 11)}, {'rows': (9, 12, 11)}, {'rows': (9, 10, 12)}]
NOTE = 'a, b and c sit in rows 9, 10 and 11 at the places the figure shows.'


def solve(rows=(9, 10, 11)):
    from math import comb
    r1, r2, r3 = rows
    return comb(r1, 2) + comb(r2, 3) + comb(r3, 2)


def check(rows=(9, 10, 11)):
    tri = [[1]]
    for _ in range(max(rows)):
        prev = tri[-1]
        tri.append([1] + [a + b for a, b in zip(prev, prev[1:])] + [1])
    r1, r2, r3 = rows
    return tri[r1][2] + tri[r2][3] + tri[r3][2]
