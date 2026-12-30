"""ข้อ 28 — A = 6 and B = 5: 665 + 55.

``check`` tries the digits; s is the 720."""
PARAMS = {'s': 720}
ANSWER = 610
VARIANTS = [{'s': 504}]


def solve(s=720):
    found = [110 * a + b - 11 * b for a in range(1, 10) for b in range(1, 10) if 110 * a + 12 * b == s]
    return found[0] if len(found) == 1 else None


def check(s=720):
    for v in range(100, 1000):
        if v // 100 == v // 10 % 10 and v % 10 and v + v % 10 * 11 == s:
            return v - v % 10 * 11
    return None

