"""ข้อ 1 — 0 < 4x − 7 ≤ 9 gives x = 2, 3, 4: three values.

``k``x exceeds ``a`` by at most ``b``. ``check`` tries whole x."""

PARAMS = {'k': 4, 'a': 7, 'b': 9}
ANSWER = 3
VARIANTS = [{'b': 20}, {'a': 8}, {'k': 3, 'a': 10, 'b': 14}]


def solve(k=4, a=7, b=9):
    return (a + b) // k - a // k


def check(k=4, a=7, b=9):
    return sum(1 for x in range(1, 200) if a < k * x and k * x - a <= b)
