"""ข้อ 39 — the largest value is 2b at (b, 0) and the smallest a/2 at (0, a/2): b = 50, a = 20, together 70.

``top`` and ``low`` are the 100 and 10. ``check`` tries whole a and b and compares the four corners."""
PARAMS = {'top': 100, 'low': 10}
ANSWER = 70
VARIANTS = [{'top': 80}, {'low': 5}, {'top': 60, 'low': 12}]


def solve(top, low):
    return top // 2 + 2 * low


def check(top, low):
    for b in range(2, 200):
        for a in range(1, b):
            P = [2 * x + y for x, y in ((a, 0), (b, 0), (0, a / 2), (0, b / 2))]
            if max(P) == top and min(P) == low:
                return a + b
    return None
