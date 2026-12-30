"""ข้อ 11 — The middle row without its ends.

``check`` looks at each cube; n is the length."""
PARAMS = {'n': 5}
ANSWER = 3
VARIANTS = [{'n': 6}]


def solve(n=5):
    return (n - 2) * (3 - 2) * (3 - 2)


def check(n=5):
    return sum(0 < x < n - 1 and 0 < y < 2 and 0 < z < 2 for x in range(n) for y in range(3) for z in range(3))

