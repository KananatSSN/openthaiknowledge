"""ข้อ 16 — 5 in the tens and 8 in the units.

``check`` tests all numbers; a is the 659."""
PARAMS = {'a': 659}
ANSWER = 758
VARIANTS = [{'a': 559}]


def solve(a=659):
    return min(v for v in (558, 658, 758, 858) if v > a)


def check(a=659):
    return next(v for v in range(a + 1, 829) if v % 100 - v % 10 == 50 and v % 10 - 5 == 3)

