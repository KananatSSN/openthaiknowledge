"""ข้อ 22 — 22, 14, 7 and 2.

``check`` runs the program for every start; n is the number of runs."""
PARAMS = {'n': 5}
ANSWER = 45
VARIANTS = [{'n': 4}]


def solve(n=5):
    now = {7}
    for _ in range(n):
        now = {y + 3 for y in now if y + 3 > 5} | {y // 2 for y in now if y % 2 == 0 and y // 2 < 6}
    return sum(now)


def check(n=5):
    total = 0
    for a in range(1, 100):
        x = a
        for _ in range(n):
            x = x - 3 if x > 5 else 2 * x
        total += a if x == 7 else 0
    return total

