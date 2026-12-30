"""ข้อ 3 — Four results are 35 and one is 47. The answer is the option number.

``check`` counts sevens; o lists factor of 7 and the number added."""
PARAMS = {'o': ((4, 7), (6, -7), (5, 0), (5, 0), (7, -2))}
ANSWER = 5
VARIANTS = [{'o': ((4, 7), (7, -2), (5, 0), (5, 0), (6, -7))}]


def solve(o=((4, 7), (6, -7), (5, 0), (5, 0), (7, -2))):
    v = [7 * a + b for a, b in o]
    return next(k for k, x in enumerate(v, 1) if v.count(x) == 1)


def check(o=((4, 7), (6, -7), (5, 0), (5, 0), (7, -2))):
    rest = [k for k, (a, b) in enumerate(o, 1) if b % 7 or a + b // 7 != 5]
    return rest[0] if len(rest) == 1 else None

