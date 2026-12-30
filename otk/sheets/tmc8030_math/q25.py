"""ข้อ 25 — Backwards: 23 ← 46 ← 92, 43, and 92 ← 184, 89, 43 ← 86. The sum is 184 + 89 + 86 = 359; the printed key gives 355.

``check`` jumps from every whole number; end is the 23."""
PARAMS = {'end': 23}
ANSWER = 359
VARIANTS = [{'end': 21}]


def solve(end=23):
    points = {end}
    for _ in range(3):
        points = {2 * n for n in points} | {n - 3 for n in points if n % 2 == 0}
    return sum(points)


def check(end=23):
    total = 0
    for m in range(-1000, 1001):
        n = m
        for _ in range(3):
            n = n // 2 if n % 2 == 0 else n + 3
        if n == end:
            total += m
    return total
