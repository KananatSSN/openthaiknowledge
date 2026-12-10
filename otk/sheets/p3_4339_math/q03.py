"""ข้อ 3 — 10 kg 5 ขีด − 8 kg 9 ขีด = 1 kg 6 ขีด = 16 ขีด short (option 1).

Each weight is (kilograms, ขีด), 10 ขีด to a kilogram. The answer is the shortfall in ขีด. ``check`` counts up from the weighed amount a ขีด at a time."""

PARAMS = {'want': (10, 5), 'got': (8, 9)}
ANSWER = 16
VARIANTS = [{'got': (7, 2)}, {'want': (12, 0)}, {'want': (4, 3), 'got': (3, 8)}]


def solve(want=(10, 5), got=(8, 9)):
    return (10 * want[0] + want[1]) - (10 * got[0] + got[1])


def check(want=(10, 5), got=(8, 9)):
    k, g = 0, list(got)
    while tuple(g) != tuple(want):
        g[1] += 1
        if g[1] == 10:
            g = [g[0] + 1, 0]
        k += 1
    return k
