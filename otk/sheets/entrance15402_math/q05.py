"""ข้อ 5 — 3y < 57 gives y < 19; the greatest odd y is 17, so x = 15.

``check`` tries odd numbers."""
PARAMS = {'n': 57}
ANSWER = 15
VARIANTS = [{'n': 45}]


def solve(n=57):
    y = (n - 1) // 3
    return (y if y % 2 else y - 1) - 2


def check(n=57):
    return max((x for x in range(-99, 100, 2) if x + x + 2 + x + 4 < n), key=lambda x: 3 * x + 6)
