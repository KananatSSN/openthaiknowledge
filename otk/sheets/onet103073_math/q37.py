"""ข้อ 37 — The boxes hold 2ⁿ⁺¹, 99 − 9n and 10n + 10: a = 512, b = 18, c = 100, and the sum is 630.

``check`` continues each row step by step."""

PARAMS = {'m': 8, 'k': 9}
ANSWER = 630
VARIANTS = [{'m': 5}, {'k': 7}, {'m': 4, 'k': 10}]


def solve(m=8, k=9):
    return 2 ** (m + 1) + (99 - 9 * k) + (10 * k + 10)


def check(m=8, k=9):
    boxes = [(4, 90, 20)]
    while len(boxes) < max(m, k):
        a, b, c = boxes[-1]
        boxes.append((a * 2, b - 9, c + 10))
    return boxes[m - 1][0] + boxes[k - 1][1] + boxes[k - 1][2]
