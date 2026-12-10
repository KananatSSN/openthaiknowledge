"""ข้อ 1 — (984 × 325) + (462 × 984) + (212 × 984) = 984 × 999 = 983,016, which leaves remainder 1 on division by 5 (option 1).

The answer is the remainder of a·x + b·a + c·a on division by m. ``check`` works with the remainders only: (a mod m)·((x + b + c) mod m) mod m."""

PARAMS = {'a': 984, 'x': 325, 'b': 462, 'c': 212, 'm': 5}
ANSWER = 1
VARIANTS = [{'a': 983}, {'m': 7}, {'x': 326, 'b': 461, 'c': 213, 'm': 9}]


def solve(a=984, x=325, b=462, c=212, m=5):
    return (a * x + b * a + c * a) % m


def check(a=984, x=325, b=462, c=212, m=5):
    return (a % m) * ((x + b + c) % m) % m
