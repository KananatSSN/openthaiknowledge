"""ข้อ 19 — 63 − 7 = 56.

``check`` tries the numbers; t is the tens digit 5 of the difference."""
PARAMS = {'t': 5}
ANSWER = 63
VARIANTS = [{'t': 7}]


def solve(t=5):
    return 10 * (t + 1) + 3


def check(t=5):
    found = [v for v in range(10, 100) if v % 10 == 3 and (v - 7) // 10 == t]
    return found[0] if len(found) == 1 else None

