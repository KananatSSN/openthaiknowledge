"""ข้อ 15 — Each upper number is the product of its two neighbours: A = 50 and B = 50 · 53 = 2650, together 2700.

``check`` writes the row; last is the 53."""
PARAMS = {'last': 53}
ANSWER = 2700
VARIANTS = [{'last': 41}]


def solve(last=53):
    return (last - 3) * (last + 1)


def check(last=53):
    row = [5]
    while row[-1] < last:
        row.append(row[-1] + 3)
    up = [a * b for a, b in zip(row, row[1:])]
    assert up[:3] == [40, 88, 154]
    return row[-2] + up[-1]

