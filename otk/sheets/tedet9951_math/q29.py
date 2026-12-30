"""ข้อ 29 — 17, 47, 77, …, 167.

``check`` writes the numbers; n is the place."""
PARAMS = {'n': 6}
ANSWER = 167
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 17 + 30 * (n - 1)


def check(n=6):
    found, x = [], 11
    while len(found) < n:
        if str(x)[-1] == '7':
            found.append(x)
        x += 3
    return found[-1]

