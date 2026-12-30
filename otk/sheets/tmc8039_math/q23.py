"""ข้อ 23 — n is a multiple of 120, the four sell 169 rooms for every 120 of n, and 3 · 169 = 507 < 600: n = 360 with the digit sum 9.

``check`` tries every n; limit is the 600."""
PARAMS = {'limit': 600}
ANSWER = 9
VARIANTS = [{'limit': 1000}]


def solve(limit=600):
    return sum(map(int, str((limit - 1) // 169 * 120)))


def check(limit=600):
    best = 0
    for n in range(1, limit):
        if n % 8 == n % 5 == n % 12 == 0 and n + n // 8 + n // 5 + n // 12 < limit:
            best = n
    return sum(map(int, str(best)))

