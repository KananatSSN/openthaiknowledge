"""ข้อ 30 — Every box is emptied by some of the 8 amounts, so N ≤ 2⁸ − 1 = 255, and the amounts 128, 64, …, 1 reach it.

``check`` empties the boxes by halving and counts the steps; k is the 8."""
PARAMS = {'k': 8}
ANSWER = 255
VARIANTS = [{'k': 5}]


def solve(k=8):
    return 2 ** k - 1


def check(k=8):
    def steps(n):
        boxes, count = set(range(1, n + 1)), 0
        while boxes:
            take = (max(boxes) + 1) // 2
            boxes = {b - take if b >= take else b for b in boxes} - {0}
            count += 1
        return count
    n = 1
    while steps(n + 1) <= k:
        n += 1
    return n
