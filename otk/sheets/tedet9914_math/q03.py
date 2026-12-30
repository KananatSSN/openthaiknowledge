"""ข้อ 3 — (a + 2)h = (3a − 1)(a + 2), so h = 3a − 1. The answer is the option number.

``check`` tests the options at several a; c is the −2."""
PARAMS = {'c': -2}
ANSWER = 4
VARIANTS = [{'c': -14}]


def solve(c=-2):
    # 3aa + 5a + c = (a + 2)(3a - 1) for c = -2
    return 4 if 3 * 4 - 10 + c == 0 else None


def check(c=-2):
    opts = (lambda a: a - 1, lambda a: a + 2, lambda a: 2 * a + 4, lambda a: 3 * a - 1, lambda a: 3 * a + 2)
    ok = [k for k, h in enumerate(opts, 1) if all((a - 2 + a + 6) * h(a) == 2 * (3 * a * a + 5 * a + c) for a in range(3, 9))]
    return ok[0] if len(ok) == 1 else None

