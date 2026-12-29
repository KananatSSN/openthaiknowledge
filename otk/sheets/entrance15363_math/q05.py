"""ข้อ 5 — P = x + 2(x + y), largest at x = 4 with x + y = 7.

``check`` tries every quarter point of the region."""
PARAMS = {'x_top': 4, 'sum_top': 7}
ANSWER = 18
VARIANTS = [{'x_top': 3}, {'sum_top': 9}]


def solve(x_top=4, sum_top=7):
    return x_top + 2 * sum_top


def check(x_top=4, sum_top=7):
    q = 4
    return max((3 * x + 2 * y) / q for x in range(q * x_top + 1) for y in range(-10 * q, 12 * q)
               if 6 * q <= x + y <= sum_top * q)
