"""ข้อ 2 — 4,535 + 2,550 = 7,085 pupils (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 4535, 'steps': [('+', 2550)]}
ANSWER = 7085
VARIANTS = [{'start': 5000}, {'steps': [('+', 1999)]}, {'start': 1234, 'steps': [('+', 876)]}]


def solve(start=4535, steps=[('+', 2550)]):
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


def check(start=4535, steps=[('+', 2550)]):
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
