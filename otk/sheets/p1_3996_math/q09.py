"""ข้อ 9 — 25 + 13 = 38 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 25, 'steps': [('+', 13)]}
ANSWER = 38
VARIANTS = [{'start': 27}, {'steps': [('+', 14)]}, {'start': 30, 'steps': [('+', 15)]}]


def solve(start=25, steps=[('+', 13)]):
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


def check(start=25, steps=[('+', 13)]):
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
