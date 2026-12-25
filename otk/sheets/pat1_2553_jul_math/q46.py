"""ข้อ 46 — the figure is a row of 14 boxes with 7 in box 4, x in box 8 and 8 in box 12. Boxes three apart are equal, so 7, x and 8 stand in for three
neighbours: x = 18 − 15 = 3.

``one``, ``two`` and ``total`` are the 7, 8 and 18. ``check`` writes the row from its first two boxes."""
PARAMS = {'one': 7, 'two': 8, 'total': 18}
ANSWER = 3
VARIANTS = [{'one': 4}, {'total': 30}, {'one': 1, 'two': 2, 'total': 10}]


def solve(one, two, total):
    return total - one - two


def check(one, two, total):
    out = set()
    for a in range(1, total):
        for b in range(1, total - a):
            row = [a, b]
            while len(row) < 14:
                row.append(total - row[-1] - row[-2])
            if row[3] == one and row[11] == two:
                out.add(row[7])
    return out.pop() if len(out) == 1 else None
