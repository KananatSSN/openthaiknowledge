"""ข้อ 29 — 28 numbers and three more.

``check`` writes the pattern; a and b are the 3 and the 7."""
PARAMS = {'a': 3, 'b': 7}
ANSWER = 31
VARIANTS = [{'a': 5, 'b': 3}]


def solve(a=3, b=7):
    k = a + b - 2
    return k * (k - 1) // 2 + a


def check(a=3, b=7):
    n, top, low = 1, 1, 2
    while (top, low) != (a, b):
        top, low, n = top + 1, low - 1, n + 1
        if low < 2:
            top, low = 1, top + 1
    return n

