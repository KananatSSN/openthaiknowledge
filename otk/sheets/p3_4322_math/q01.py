"""ข้อ 1 — notes 100 + 100 + 50 and coins 5 + 2 + 1 make 258.00 baht (option 4).

The answer is the total in baht. ``check`` counts in satang."""

PARAMS = {'items': [100, 100, 50, 5, 2, 1]}
ANSWER = 258
VARIANTS = [{'items': [100, 50, 20, 10, 5, 1]}, {'items': [500, 100, 2, 1]}, {'items': [1000, 20, 20, 10, 10, 5]}]


def solve(items=[100, 100, 50, 5, 2, 1]):
    return sum(items)


def check(items=[100, 100, 50, 5, 2, 1]):
    satang = 0
    for x in items:
        satang += 100 * x
    return satang // 100
