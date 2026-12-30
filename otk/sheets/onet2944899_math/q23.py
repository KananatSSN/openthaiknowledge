"""ข้อ 23 — One number must be 4; then the middle is 5 and the other number: (5 + x)/2 = 6 gives x = 7. The sum is 11.

``check`` tries all pairs up to 30; m is the median."""
PARAMS = {'m': 6}
ANSWER = 11
VARIANTS = [{'m': 5.5}]


def solve(m=6):
    return 4 + round(2 * m - 5)


def check(m=6):
    found = set()
    for x in range(1, 31):
        for y in range(x, 31):
            v = sorted([3, 4, 4, 5, 8, 8, 9, 10, x, y])
            if (v[4] + v[5]) / 2 == m and all(v.count(4) > v.count(w) for w in v if w != 4):
                found.add(x + y)
    return found.pop() if len(found) == 1 else tuple(sorted(found))

