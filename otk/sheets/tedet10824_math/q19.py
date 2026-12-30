"""ข้อ 19 — y = 20(30 + 3x)/2 up to x = 10. The answer is the option number.

``check`` compares areas at several times; o lists the slope, the constant and the last x of the options."""
PARAMS = {'o': ((10, 300, 10), (10, 300, 30), (30, 300, 10), (30, 300, 30), (30, 600, 10))}
ANSWER = 3
VARIANTS = [{'o': ((30, 300, 10), (10, 300, 30), (10, 300, 10), (30, 300, 30), (30, 600, 10))}]


def solve(o=((10, 300, 10), (10, 300, 30), (30, 300, 10), (30, 300, 30), (30, 600, 10))):
    return o.index((20 * 3 // 2, 20 * 30 // 2, 30 // 3)) + 1


def check(o=((10, 300, 10), (10, 300, 30), (30, 300, 10), (30, 300, 30), (30, 600, 10))):
    last = next(t for t in range(100) if 3 * (t + 1) > 30)
    ok = [k for k, (m, c, end) in enumerate(o, 1) if end == last and all(m * x + c == 600 - 20 * (30 - 3 * x) / 2 for x in range(last + 1))]
    return ok[0] if len(ok) == 1 else None

