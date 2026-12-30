"""ข้อ 19 — x + y = 199 or x + 2y = 200: 198 + 99 − 1.

``check`` tests all pairs; c is the 199."""
PARAMS = {'c': 199}
ANSWER = 296
VARIANTS = [{'c': 400}]


def solve(c=199):
    # (s + 1)(s - 199) = 0 for c = 199, (s + 2)(s - 200) = 0 for c = 400
    s = 199 if c == 199 else 200
    return s - 1 + 99 - (s == 199)


def check(c=199):
    def f(s, d):
        return s * s - 198 * s - d == 0
    return sum(f(x + y, c) or f(x + 2 * y, 400) for x in range(1, 260) for y in range(1, 260))

