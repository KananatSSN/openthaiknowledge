"""ข้อ 20 — y = 112, and the sum 954 leaves 221 for x + y.

``check`` tries x and y; m is the mean."""
PARAMS = {'m': 106}
ANSWER = 221
VARIANTS = [{'m': 105.5}]


def solve(m=106):
    return 9 * m - (98 + 100 + 101 + 104 + 109 + 110 + 111)


def check(m=106):
    for x in range(208, 219):
        for y in range(111, 200):
            if y - 98 == 14 and (98 + 100 + 101 + 104 + x / 2 + 109 + 110 + 111 + y) / 9 == m:
                return x / 2 + y
