"""ข้อ 8 — rows of 9, 4 and 5 suns (18 in all) even out at 6 a row, which needs at least 3 moves (option 2).

The answer is the fewest single moves that make every row equal. ``check`` moves one sun at a time from the fullest row to the emptiest."""

PARAMS = {'rows': [9, 4, 5]}
ANSWER = 3
VARIANTS = [{'rows': [10, 4, 4]}, {'rows': [8, 2, 5]}, {'rows': [7, 7, 1]}]


def solve(rows=[9, 4, 5]):
    m, r = divmod(sum(rows), len(rows))
    return sum(x - m for x in rows if x > m) if r == 0 else None


def check(rows=[9, 4, 5]):
    rows = list(rows)
    k = 0
    while max(rows) != min(rows):
        rows[rows.index(max(rows))] -= 1
        rows[rows.index(min(rows))] += 1
        k += 1
        if k > 1000:
            return None
    return k
