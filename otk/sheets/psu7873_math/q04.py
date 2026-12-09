"""ข้อ 4 — undoing the moves from (−2, 5): down 2 to (−2, 3), reflect to (−2, −3), right 3 to (1, −3): 2a − 3b = 11.

The answer is 2a − 3b. ``check`` searches a, b by applying the moves forward."""

PARAMS = {'left': 3, 'up': 2, 'end': (-2, 5)}
ANSWER = 11
VARIANTS = [{'left': 5}, {'up': 4}, {'end': (1, 1)}]


def solve(left=3, up=2, end=(-2, 5)):
    a = end[0] + left
    b = -(end[1] - up)
    return 2 * a - 3 * b


def check(left=3, up=2, end=(-2, 5)):
    for a in range(-50, 51):
        for b in range(-50, 51):
            x, y = a - left, b
            x, y = x, -y
            if (x, y + up) == tuple(end):
                return 2 * a - 3 * b
    return None
