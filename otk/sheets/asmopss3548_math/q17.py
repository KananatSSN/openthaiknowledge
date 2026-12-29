"""ข้อ 17 — The first three rows have 54 seats and all fourteen 406: 0.9(54·3 + 352·2.2) = 842.76.

``check`` goes row by row."""
PARAMS = {'rows': 14}
ANSWER = 842.76
VARIANTS = [{'rows': 10}]


def solve(rows=14):
    seats = rows * (2 * 16 + 2 * (rows - 1)) // 2
    return 0.9 * (54 * 3 + (seats - 54) * 2.2)


def check(rows=14):
    return sum((14 + 2 * r) * 0.9 * (3 if r <= 3 else 2.2) for r in range(1, rows + 1))
