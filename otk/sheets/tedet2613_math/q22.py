"""ข้อ 22 — A = 6, B = 5 and C = 3.

``check`` tries the numbers; t is the 27."""
PARAMS = {'t': 27}
ANSWER = 4
VARIANTS = [{'t': 28}]


def solve(t=27):
    a = next(v for v in (6, 7) if (t - 13 - 2 - v) % 2 == 0)
    return a - 2


def check(t=27):
    found = {a - b + c for a in range(6, 8) for b in range(t) for c in range(t) if b == c + 2 and 5 + 8 + a + b + c == t}
    return found.pop() if len(found) == 1 else None

