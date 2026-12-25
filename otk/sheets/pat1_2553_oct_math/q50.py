"""ข้อ 50 — the centre is 10 + 3 − 7 = 6, each line adds to 18, the left corners are 9 and 5, and x = 4.

``given`` are the 7, 10 and 3. ``check`` tries the common sum and the centre."""
PARAMS = {'given': (7, 10, 3)}
ANSWER = 4
VARIANTS = [{'given': (6, 9, 2)}, {'given': (8, 11, 4)}, {'given': (12, 18, 4)}]


def solve(given):
    a, b, c = given
    e = b + c - a                                         # 7 + e + (S − 13) = S
    s = 3 * e
    return s - (s - e - c) - (s - b - c)


def check(given):
    a, b, c = given
    out = set()
    for s in range(b + c + 1, 100):
        for e in range(1, s):
            low, top = s - b - c, s - e - c
            mid, right = s - e - b, s - a - c
            x = s - e - right
            grid = ((top, mid, a), (x, e, right), (low, b, c))
            lines = list(grid) + list(zip(*grid)) + [(top, e, c), (a, e, low)]
            if all(sum(v) == s for v in lines) and all(v > 0 for row in grid for v in row):
                out.add(x)
    return out.pop() if len(out) == 1 else None
