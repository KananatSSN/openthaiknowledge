"""ข้อ 10 — 876, 654, 543, 321 and 765.

``check`` fills the rows; p lists the place and the number printed in each row."""
PARAMS = {'p': ((1, 7), (0, 6), (1, 4), (2, 1), (1, 6))}
ANSWER = 3
VARIANTS = [{'p': ((1, 7), (0, 6), (1, 4), (2, 1), (1, 8))}]


def solve(p=((1, 7), (0, 6), (1, 4), (2, 1), (1, 6))):
    return sum(v + k - 5 in (0, 1, 2) and v != 5 for k, v in p)


def check(p=((1, 7), (0, 6), (1, 4), (2, 1), (1, 6))):
    n = 0
    for k, v in p:
        row = next(r for r in ([m + 1, m, m - 1] for m in range(20)) if r[k] == v)
        row[k] = None
        n += row.count(5)
    return n

