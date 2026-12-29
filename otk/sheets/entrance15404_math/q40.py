"""ข้อ 40 — (1/x − 1/y)(x − y) = −(x − y)²/(xy), which is positive when x and y have different signs.

``check`` tests pairs."""
PARAMS = {'joint': '-'}                         # 1/x − 1/y, or 1/x + 1/y over 1/(x + y)
ANSWER = '2'
VARIANTS = [{'joint': '+'}]


def solve(joint='-'):
    return '2' if joint == '-' else '1'         # (x + y)²/(xy)


def check(joint='-'):
    R = [k / 2 for k in range(-7, 8) if k]
    s = 1 if joint == '+' else -1
    P = [(x, y) for x in R for y in R if x != y and x + y != 0]
    real = [(x, y) for x, y in P if (1 / x + s / y) * (x + s * y) >= 0]
    t = (lambda x, y: x * y > 0, lambda x, y: x * y < 0, lambda x, y: x != y, lambda x, y: x > y, lambda x, y: x < y)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if [p for p in P if f(*p)] == real)
