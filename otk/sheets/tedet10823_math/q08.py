"""ข้อ 8 — Only f(1) = a + b + c is positive. The answer is the option number.

``check`` computes the signs for concrete roots; v is the root on the right."""
PARAMS = {'v': 1.6}
ANSWER = 1
VARIANTS = [{'v': 0.5}]


def solve(v=1.6):
    # f(1) > 0 exactly if the right root lies beyond 1
    return 1 if v > 1 else None


def check(v=1.6):
    sets = set()
    for u in (-0.7, -0.4, -0.2):
        a, b, c = -1.0, u + v, -u * v
        if b <= 0:
            continue
        sign = [x > 0 for x in (a + b + c, a - b + c, 2 * a + b, a * b * c, 4 * a - 2 * b + c)]
        sets.add(sign.index(True) + 1 if sign.count(True) == 1 else None)
    return sets.pop() if len(sets) == 1 else None

