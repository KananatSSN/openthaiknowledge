"""ข้อ 7 — N = 2¹⁰¹ − 2, which is a hundred digits 1 and one 0.

``check`` divides by 2 again and again; first is the exponent of the first term."""
PARAMS = {'first': 1}
ANSWER = 1
VARIANTS = [{'first': 4}]


def solve(first=1):
    return first


def check(first=1):
    n, zeros = sum(2 ** k for k in range(first, 101)), 0
    while n:
        n, d = divmod(n, 2)
        zeros += d == 0
    return zeros

