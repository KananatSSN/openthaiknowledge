"""ข้อ 21 — The digits go down by one: 876.

``check`` tests the numbers; m is the 700."""
PARAMS = {'m': 700}
ANSWER = 876
VARIANTS = [{'m': 600}]


def solve(m=700):
    ok = [111 * c + 210 for c in range(0, 8, 2) if 111 * c + 210 > m]
    return min(ok)


def check(m=700):
    for v in range(m + 1, 1000):
        a, b, c = v // 100, v // 10 % 10, v % 10
        if v % 2 == 0 and v - (100 * a + 10 * c + b) == 9 and v - (100 * b + 10 * a + c) == 90:
            return v
    return None

