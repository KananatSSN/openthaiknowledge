"""ข้อ 5 — 31,590 + 16,785 = 48,375 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 31590, 'steps': [('+', 16785)]}
ANSWER = 48375
VARIANTS = [{'start': 30000}, {'steps': [('+', 15555)]}, {'start': 4567, 'steps': [('+', 3210)]}]


def solve(start=31590, steps=[('+', 16785)]):
    v = start
    for op, x in steps:
        if op == "+":
            v += x
        elif op == "-":
            v -= x
        elif op == "*":
            v *= x
        else:
            q, r = divmod(v, x)
            if r:
                return None
            v = q
    return v


def check(start=31590, steps=[('+', 16785)]):
    v = start
    for op, x in steps:
        if op in "+-":
            v = v + x if op == "+" else v - x
        elif op == "*":
            t = 0
            for _ in range(x):
                t += v
            v = t
        else:
            q = 0
            while v >= x:
                v -= x
                q += 1
            if v:
                return None
            v = q
    return v
