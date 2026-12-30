"""ข้อ 24 — The four numbers are 120, 15, 24 and 10 times a whole number, together 169k < 600: 507 cars.

``check`` tries every number of the first; limit is the 600."""
PARAMS = {'limit': 600}
ANSWER = 507
VARIANTS = [{'limit': 1000}]


def solve(limit=600):
    return (limit - 1) // 169 * 169


def check(limit=600):
    best = 0
    for n in range(1, limit):
        if n % 8 == n % 5 == n % 12 == 0 and n + n // 8 + n // 5 + n // 12 < limit:
            best = n + n // 8 + n // 5 + n // 12
    return best

