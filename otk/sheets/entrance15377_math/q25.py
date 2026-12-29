"""ข้อ 25 — 1 − 2 + a = 7 gives a = 8; at 0 the sides are −8 and 8.

``check`` finds a from values close to 1 and compares the sides of 0."""
PARAMS = {'left': -8}
ANSWER = 'a = 8, ไม่ต่อเนื่อง'
VARIANTS = [{'left': 8}]


def solve(left=-8):
    a = 7 + 1
    return f"a = {a}, {'ต่อเนื่อง' if left == a else 'ไม่ต่อเนื่อง'}"


def check(left=-8):
    h = 1e-9
    a = next(a for a in range(-50, 51) if abs((1 - h) ** 2 - 2 * (1 - h) + a - (8 - 1)) < 1e-6)
    joined = abs((h * h - 2 * h + a) - (0 + left)) < 1e-6
    return f"a = {a}, {'ต่อเนื่อง' if joined else 'ไม่ต่อเนื่อง'}"
