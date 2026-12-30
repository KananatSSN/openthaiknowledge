"""ข้อ 16 — 20% of 20% are 24 pupils.

``check`` tries the numbers of pupils; n is the 24."""
PARAMS = {'n': 24}
ANSWER = 600
VARIANTS = [{'n': 36}]


def solve(n=24):
    return 25 * n


def check(n=24):
    for total in range(100, 5000, 20):
        toys = total * (100 - 30 - 25 - 25) // 100
        if toys * (100 - 45 - 10 - 25) == 100 * n:
            return total
    return None

