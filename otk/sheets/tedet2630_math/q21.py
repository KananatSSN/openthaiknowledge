"""ข้อ 21 — 30 is a quarter.

``check`` tries the numbers; r is the 30."""
PARAMS = {'r': 30}
ANSWER = 120
VARIANTS = [{'r': 25}]


def solve(r=30):
    return 4 * r


def check(r=30):
    for n in range(1, 1000):
        if n % 2 == 0:
            left = n // 2
            if left % 2 == 0 and left // 2 == r:
                return n
    return None

