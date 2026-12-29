"""ข้อ 35 — the coefficients of variation are 2 and 1.8, so the second set varies less.

``check`` scales both sets to the same mean and compares the deviations."""
PARAMS = {'one': (6, 12), 'two': (10, 18)}
ANSWER = '2'
VARIANTS = [{'two': (10, 20)}, {'two': (8, 18)}]


def solve(one=(6, 12), two=(10, 18)):
    a, b = one[1] / one[0], two[1] / two[0]
    return '3' if a == b else '1' if a < b else '2'


def check(one=(6, 12), two=(10, 18)):
    a, b = one[1] * two[0], two[1] * one[0]     # both means become the product of the two
    return '123'[(a > b) + 2 * (a == b)]
