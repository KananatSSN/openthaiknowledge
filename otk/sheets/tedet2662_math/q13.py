"""ข้อ 13 — 6 = 4 + 2.

``check`` tests the numbers with fitting digits; a is the 2 added."""
PARAMS = {'a': 2}
ANSWER = 64
VARIANTS = [{'a': 8}]


def solve(a=2):
    found = [v for v in range(16, 100, 8) if v % 10 + a == v // 10]
    return found[0] if len(found) == 1 else None


def check(a=2):
    found = [10 * (u + a) + u for u in range(10 - a) if (10 * (u + a) + u) % 8 == 0]
    return found.pop() if len(found) == 1 else None

