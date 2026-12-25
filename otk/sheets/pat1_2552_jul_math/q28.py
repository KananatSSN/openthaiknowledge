"""ข้อ 28 — the corners (0, 20), (10, 15) and (20, 0) give 80, 110 and 100: the largest is 110.

``w`` are the weights 5 and 4. ``check`` uses all whole points."""
PARAMS = {'w': (5, 4)}
ANSWER = 110
VARIANTS = [{'w': (1, 4)}, {'w': (5, 1)}, {'w': (2, 3)}]


def solve(w):
    return max(w[0] * x + w[1] * y for x, y in ((0, 0), (0, 20), (10, 15), (20, 0)))


def check(w):
    return max(w[0] * x + w[1] * y for x in range(41) for y in range(41) if x + 2 * y <= 40 and 3 * x + 2 * y <= 60)
