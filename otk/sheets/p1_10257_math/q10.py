"""ข้อ 10 — A + 2 = 9, 2 + B + 3 = 9 and 3 + C = 9 give A = 7, B = 4, C = 6: A + B + C = 17.

The answer is A + B + C. ``check`` tries every digit for A, B and C."""

PARAMS = {'total': 9, 'x': 2, 'y': 3}
ANSWER = 17
VARIANTS = [{'total': 10}, {'x': 1}, {'total': 8, 'x': 3, 'y': 1}]


def solve(total=9, x=2, y=3):
    return (total - x) + (total - x - y) + (total - y)


def check(total=9, x=2, y=3):
    for A in range(10):
        for B in range(10):
            for C in range(10):
                if A + x == total and x + B + y == total and y + C == total:
                    return A + B + C
    return None
