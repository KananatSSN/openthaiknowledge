"""ข้อ 1 — One more than 78.

``check`` looks for the number between its neighbours; a is the 77."""
PARAMS = {'a': 77}
ANSWER = 79
VARIANTS = [{'a': 57}]


def solve(a=77):
    return a + 2


def check(a=77):
    return next(v for v in range(1000) if a + 1 < v < a + 3)

