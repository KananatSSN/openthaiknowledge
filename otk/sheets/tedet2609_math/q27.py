"""ข้อ 27 — 5, 9 and 5 people.

``check`` tries the numbers; t is the 19."""
PARAMS = {'t': 19}
ANSWER = 14
VARIANTS = [{'t': 18}]


def solve(t=19):
    return 2 * t - 10 - 14


def check(t=19):
    found = {a + b for a in range(t + 1) for b in range(t + 1 - a) if a + (t - a - b) == 10 and b + (t - a - b) == 14}
    return found.pop() if len(found) == 1 else None

