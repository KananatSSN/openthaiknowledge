"""ข้อ 2.3 — d = 4 gives 11 ♥ 4 = 3 and 3 ♥ 11 = 2; d = 1, 2, 3 give 0 (undefined next), 0 and 1.

The answer is the least d. ``check`` defines ♥ from the larger and smaller numbers directly."""

PARAMS = {'a': 11, 'r': 2}
ANSWER = 4
VARIANTS = [{'r': 1}, {'a': 13}, {'a': 17, 'r': 3}]


def solve(a=11, r=2):
    for d in range(1, 10 ** 4):
        x = max(a, d) % min(a, d)
        if x == 0:
            continue
        if max(x, a) % min(x, a) == r:
            return d
    return None


def check(a=11, r=2):
    heart = lambda x, y: (x if x > y else y) - (x if x > y else y) // (y if x > y else x) * (y if x > y else x)
    d = 1
    while True:
        x = heart(a, d)
        if x > 0 and heart(x, a) == r:
            return d
        d += 1
