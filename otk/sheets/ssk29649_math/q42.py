"""ข้อ 2.7 — seen as a triangle from all four sides, the pile is a square pyramid of 1 + 4 + 9 + 16 = 30 balls.

The answer is the balls. The pile is read as square-based (a triangular base shows only three sides). ``check`` builds the layers."""

PARAMS = {'layers': 4}
ANSWER = 30
VARIANTS = [{'layers': 3}, {'layers': 5}, {'layers': 7}]


def solve(layers=4):
    return layers * (layers + 1) * (2 * layers + 1) // 6


def check(layers=4):
    return sum(1 for k in range(1, layers + 1) for x in range(k) for y in range(k))
