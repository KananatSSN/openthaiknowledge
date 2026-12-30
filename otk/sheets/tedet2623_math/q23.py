"""ข้อ 23 — 3A = 4B.

``check`` tries weights; n is the 12."""
PARAMS = {'n': 12}
ANSWER = 16
VARIANTS = [{'n': 9}]


def solve(n=12):
    return n * (6 - 2) // (6 - 3)


def check(n=12):
    for a in range(1, 30):
        for b in range(1, 30):
            if 3 * a + 6 * b == 6 * a + 2 * b and n * a % b == 0:
                return n * a // b
    return None

