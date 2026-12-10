"""ข้อ 6 — 5 and 9 dolls even out at 7 each, so เอมี่ needs 2 from โมโม (option 2).

The answer is how many to pass from the larger to the smaller to make them equal. ``check`` passes one at a time."""

PARAMS = {'a': 5, 'b': 9}
ANSWER = 2
VARIANTS = [{'b': 11}, {'a': 1}, {'a': 4, 'b': 16}]


def solve(a=5, b=9):
    return (b - a) // 2 if (b - a) % 2 == 0 else None


def check(a=5, b=9):
    k = 0
    while a < b:
        a, b, k = a + 1, b - 1, k + 1
    return k if a == b else None
