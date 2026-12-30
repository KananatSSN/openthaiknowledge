"""ข้อ 6 — 2 + 1 + 3 + 1 + 4 + 1 + 5 + 1.

``check`` adds the new cubes; n is the 4th figure."""
PARAMS = {'n': 4}
ANSWER = 18
VARIANTS = [{'n': 5}]


def solve(n=4):
    return sum(k + 1 + 1 for k in range(1, n + 1))


def check(n=4):
    total, new = 3, 4
    for _ in range(n - 1):
        total += new
        new += 1
    return total

