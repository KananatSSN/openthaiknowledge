"""ข้อ 14 — y = 4 and x = 6, and two right answers give 3, 5 or 6 points.

``check`` tries x and y; p is the 40%."""
PARAMS = {'p': 40}
ANSWER = 15
VARIANTS = [{'p': 50}]


def solve(p=40):
    y = 30 * p // 100 - 5 - 3
    return 6 + 5 + y


def check(p=40):
    for x in range(31):
        for y in range(31):
            count = (1, 2, x, 6, 3, 5, y, 3)
            if sum(count) == 30 and 100 * sum(count[5:]) == 30 * p:
                return sum(count[s] for s in range(8) if bin(s).count('1') == 2)
    return None

