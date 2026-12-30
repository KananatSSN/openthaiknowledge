"""ข้อ 21 — x/2 is 2/5 of 45.

``check`` tries x with the areas for height 2; a is the upper side."""
PARAMS = {'a': 45}
ANSWER = 36
VARIANTS = [{'a': 50}]


def solve(a=45):
    return 2 * a * 2 // 5


def check(a=45):
    return next(x for x in range(1, a + 1) if 3 * x == 2 * (a + a - x))

