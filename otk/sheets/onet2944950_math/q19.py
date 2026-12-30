"""ข้อ 19 — Left: 2 · (2 + π) on top and 2π − 4 below, together 4π; right: 4 + 2(4 − π) = 12 − 2π. The sum (12 + 2π)a² is 84 + 44 = 128.

``check`` counts small squares on the grid; s is a²."""
PARAMS = {'s': 7}
ANSWER = 128
TOL = 0.12
VARIANTS = [{'s': 14}]


def solve(s=7):
    p = 22 / 7
    return s * (4 * p + 12 - 2 * p)


def check(s=7):
    n, count = 200, 0
    for i in range(9 * n):
        for j in range(5 * n):
            x, y = (i + 0.5) / n, (j + 0.5) / n                   # y goes down from the top edge
            u = abs(x - 3)
            if x < 6:
                white = u + abs(y - 3) < 2
                lobe = (u - 1) ** 2 + (y - 1) ** 2 < 1 or (u - 2) ** 2 + (y - 2) ** 2 < 1
                if y < 3:
                    count += not white and (lobe or (1 < y and u < 2))
                else:
                    count += not white and (x - 3) ** 2 + (y - 3) ** 2 < 4
            if x >= 5 and abs(y - 3) < 2:
                count += x - 7 + abs(y - 3) < 2 if x >= 7 else (x - 5) ** 2 + (2 - abs(y - 3)) ** 2 > 4
    return s * count / n / n

