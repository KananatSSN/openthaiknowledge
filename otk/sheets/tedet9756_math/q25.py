"""ข้อ 25 — The slope b/a must lie from 1/2 to 2.

``check`` tests on which sides of the line the corners lie; n is the largest number 8."""
PARAMS = {'n': 8}
ANSWER = 40
VARIANTS = [{'n': 6}]


def solve(n=8):
    return sum(min(n, 2 * a) - (a + 1) // 2 + 1 for a in range(1, n + 1))


def check(n=8):
    count = 0
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            side = [a * y - b * x for x, y in ((3, 6), (1, 1), (8, 4))]
            count += min(side) <= 0 <= max(side)
    return count

