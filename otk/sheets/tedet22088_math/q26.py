"""ข้อ 26 — Two of every six numbers stay.

``check`` crosses out the numbers; n is the position."""
PARAMS = {'n': 333}
ANSWER = 997
VARIANTS = [{'n': 250}]


def solve(n=333):
    a, b = divmod(n - 1, 2)
    return 6 * a + (1, 5)[b]


def check(n=333):
    k = left = 0
    while left < n:
        k += 1
        left += k % 2 != 0 and k % 3 != 0
    return k

