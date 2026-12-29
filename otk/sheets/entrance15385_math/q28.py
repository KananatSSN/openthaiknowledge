"""ข้อ 28 — 6.5 is the top of the class 4–6, so (20 + a)/4 = 2 + a and a = 4: 14 children.

``check`` tries a and reads the percentile from the table."""
PARAMS = {'rest': (8, 7, 3)}
ANSWER = 14
VARIANTS = [{'rest': (11, 7, 3)}, {'rest': (8, 7, 9)}]


def solve(rest=(8, 7, 3)):
    # 2 + a is a third of the children in the last three classes
    return sum(rest) / 3 + rest[0]


def check(rest=(8, 7, 3)):
    for a in range(1, 60):
        f = (2, a, *rest)
        need, low = sum(f) / 4, 0.5
        for n in f:
            if need <= n:
                break
            need, low = need - n, low + 3
        if abs(low + 3 * need / n - 6.5) < 1e-9:
            return 2 + a + rest[0]
