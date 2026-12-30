"""ข้อ 23 — Three times 4 · 8.

``check`` tries sizes for the small squares; a is the side of the big square."""
PARAMS = {'a': 8}
ANSWER = 96
VARIANTS = [{'a': 10}]


def solve(a=8):
    return 3 * 4 * a


def check(a=8):
    sums = set()
    for x in range(1, a):
        for y in range(1, a - 1):
            for z in range(1, a - y):
                right = (x, a - x)
                below = (y, z, a - y - z)
                sums.add(sum(4 * s for s in (a, *right, *below)))
    assert len(sums) == 1
    return sums.pop()

