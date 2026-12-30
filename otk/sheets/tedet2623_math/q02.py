"""ข้อ 2 — One more 7 and one more 6.

``check`` solves both lines by trying; a is the 7."""
PARAMS = {'a': 7}
ANSWER = 13
VARIANTS = [{'a': 9}]


def solve(a=7):
    return a + (a * 6 - 36)


def check(a=7):
    square = next(v for v in range(99) if a * 5 + v == a * 6)
    triangle = next(v for v in range(99) if 6 + 6 + 6 + 6 + 6 + 6 + v == a * 6)
    return square + triangle

