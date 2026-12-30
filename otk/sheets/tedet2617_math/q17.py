"""ข้อ 17 — The empty corner is in both sums.

``check`` tries the numbers; a is the 16."""
PARAMS = {'a': 16}
ANSWER = 10
VARIANTS = [{'a': 19}]


def solve(a=16):
    return a + 9 - 15


def check(a=16):
    found = {v for corner in range(20) for v in range(50) if a + corner + 9 == corner + v + 15}
    return found.pop() if len(found) == 1 else None

