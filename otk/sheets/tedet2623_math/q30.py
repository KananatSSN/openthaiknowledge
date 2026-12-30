"""ข้อ 30 — 4 + 6 + 4 donors.

``check`` tries the numbers; s is the 510."""
PARAMS = {'s': 510}
ANSWER = 464
VARIANTS = [{'s': 505}]


def solve(s=510):
    x = (s - 14 * 35) // 5
    return 100 * x + 10 * (14 - 2 * x) + x


def check(s=510):
    for v in range(100, 1000):
        a, b, c = v // 100, v // 10 % 10, v % 10
        if a == c and a + b + c == 14 and 25 * a + 35 * b + 50 * c == s:
            return v
    return None
