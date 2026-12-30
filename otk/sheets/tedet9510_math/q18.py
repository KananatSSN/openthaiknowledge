"""ข้อ 18 — 250, 400, 900.

``check`` tries the amount; r is the rest at the end."""
PARAMS = {'r': 50}
ANSWER = 900
VARIANTS = [{'r': 40}]


def solve(r=50):
    x = r + 200
    x = 2 * (x - 50)
    return 2 * (x + 50)


def check(r=50):
    for n in range(100, 2000, 2):
        left = n - (n / 2 + 50)
        left -= left / 2 - 50
        if left - 200 == r:
            return n
    return None

