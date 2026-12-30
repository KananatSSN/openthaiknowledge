"""ข้อ 29 — The fourth basket has 7 or 8 balls, so the first 20 or 18.

``check`` tries the first basket; t is the 60."""
PARAMS = {'t': 60}
ANSWER = 18
VARIANTS = [{'t': 61}]


def solve(t=60):
    return min(t - 11 - 6 - 9 - 2 * d for d in range(7, 11) if t - 26 - 2 * d > d + 9 > 11)


def check(t=60):
    for a in range(1, t):
        for b in range(12, a):
            d = b - 9
            if 11 > d > 11 - 5 and a + b + 11 + d + 6 == t:
                return a
    return None

