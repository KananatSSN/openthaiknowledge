"""ข้อ 14 — The first bangs come together: 0–9, 0–18 in twos and 0–27 in threes are 19 different minutes.

``check`` listens minute by minute; n is the number of crackers."""
PARAMS = {'n': 10}
ANSWER = 19
VARIANTS = [{'n': 5}]


def solve(n=10):
    return len({k * i for k in (1, 2, 3) for i in range(n)})


def check(n=10):
    left, heard = {1: n, 2: n, 3: n}, 0
    for minute in range(3 * n):
        now = [k for k in left if minute % k == 0 and left[k]]
        for k in now:
            left[k] -= 1
        heard += bool(now)
    return heard

