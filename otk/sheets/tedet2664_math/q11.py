"""ข้อ 11 — 48 apples, so 54 − 6.

``check`` tries the numbers; a lists the rows of apples."""
PARAMS = {'a': (6, 6, 9, 9, 9, 9)}
ANSWER = 3
VARIANTS = [{'a': (7, 7, 9, 9, 9, 9)}]


def solve(a=(6, 6, 9, 9, 9, 9)):
    return (9 * 6 - sum(a)) // 2


def check(a=(6, 6, 9, 9, 9, 9)):
    return next(v for v in range(28) if 9 * 6 - v * 2 == sum(a))

