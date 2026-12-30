"""ข้อ 24 — 3,113 and 2,864.

``check`` tries the numbers of August; n lists the numbers of September and d the changes."""
PARAMS = {'n': (2924, 3099, 1896, 3542, 2561), 'd': (-189, 32, -1205, 678, -332)}
ANSWER = 249
VARIANTS = [{'n': (2924, 3099, 1896, 3542, 2561), 'd': (-199, 32, -1205, 678, -332)}]


def solve(n=(2924, 3099, 1896, 3542, 2561), d=(-189, 32, -1205, 678, -332)):
    august = [a - b for a, b in zip(n, d)]
    return max(august) - min(august)


def check(n=(2924, 3099, 1896, 3542, 2561), d=(-189, 32, -1205, 678, -332)):
    august = [next(x for x in range(9999) if x + b == a) for a, b in zip(n, d)]
    return max(x - y for x in august for y in august)

