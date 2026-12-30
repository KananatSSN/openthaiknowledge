"""ข้อ 26 — Door d is changed ⌊50/d⌋ times.

``check`` opens and closes the doors; n is the 50 rounds."""
PARAMS = {'n': 50}
ANSWER = 8
VARIANTS = [{'n': 60}]


def solve(n=50):
    return sum(n // d % 2 for d in range(1, 21))


def check(n=50):
    doors = [False] * 21
    for r in range(1, n + 1):
        for d in range(1, 21):
            if r % d == 0:
                doors[d] = not doors[d]
    return sum(doors)

