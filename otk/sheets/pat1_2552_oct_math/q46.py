"""ข้อ 46 — C(7, 2) = 21 matches.

``n`` is the number of teams. ``check`` lists the pairs."""
PARAMS = {'n': 7}
ANSWER = 21
VARIANTS = [{'n': 2}, {'n': 10}, {'n': 5}]


def solve(n):
    return n * (n - 1) // 2


def check(n):
    return len({frozenset((a, b)) for a in range(n) for b in range(n) if a != b})
