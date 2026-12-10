"""ข้อ 2 — A from 11, 22, …, 99 and B from −7, …, −49; the sums that are not positive are 14 different numbers.

The answer is the number of different non-positive sums. ``check`` lists every pair."""

PARAMS = {'a': (11, 100), 'b': (7, 50)}
ANSWER = 14
VARIANTS = [{'a': (12, 100)}, {'b': (6, 50)}, {'a': (9, 60), 'b': (5, 40)}]


def solve(a=(11, 100), b=(7, 50)):
    As = list(range(a[0], a[1], a[0]))
    Bs = [-k for k in range(b[0], b[1], b[0])]
    return len({x + y for x in As for y in Bs if x + y <= 0})


def check(a=(11, 100), b=(7, 50)):
    vals = set()
    for x in range(1, a[1]):
        for y in range(-b[1] + 1, 0):
            if x % a[0] == 0 and y % b[0] == 0 and x + y <= 0:
                vals.add(x + y)
    return len(vals)
