"""ข้อ 17 — 2 < |x| < 5 without x = 3: −4, −3, 4, three numbers.

``check`` tests whole numbers; c is the 10."""
PARAMS = {'c': 10}
ANSWER = 3
VARIANTS = [{'c': 6}]


def solve(c=10):
    r = (49 - 4 * c) ** 0.5
    inside = [k for k in range(1, 50) if (7 - r) / 2 < k < (7 + r) / 2]
    return 2 * len(inside) - (3 in inside)


def check(c=10):
    return sum(x != 3 and (x * x - 7 * abs(x) + c) / (x * x - 6 * x + 9) < 0 for x in range(-100, 101))
