"""ข้อ 11 — A = {2, 3, 4} and B′ is −1 < x < 3, so only 2 is left.

``check`` tests whole numbers."""
PARAMS = {'r': 2}
ANSWER = '2'
VARIANTS = [{'r': 3}, {'r': 4}]


def solve(r=2):
    return ', '.join(str(x) for x in range(max(3 - r + 1, 0), min(3 + r - 1, 2) + 1))


def check(r=2):
    return ', '.join(str(x) for x in range(-50, 51) if abs(x - 3) < r and not (1 + x) * (3 - x) <= 0)
