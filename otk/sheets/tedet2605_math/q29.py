"""ข้อ 29 — b and c are both odd (25) or both even (16).

``check`` tests the numbers; m is the largest digit."""
PARAMS = {'m': 9}
ANSWER = 41
VARIANTS = [{'m': 7}]


def solve(m=9):
    return ((m + 1) // 2) ** 2 + (m // 2) ** 2


def check(m=9):
    n = 0
    for k in range(111, 1000):
        a, b, c = map(int, str(k))
        n += min(a, b, c) > 0 and max(a, b, c) <= m and 2 * a == b + c
    return n

