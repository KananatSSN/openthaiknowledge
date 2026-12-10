"""ข้อ 10 — sold plus left: 24 + 13 = 37 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 24, 'steps': [('+', 13)]}
ANSWER = 37
VARIANTS = [{'start': 26}, {'steps': [('+', 14)]}, {'start': 29, 'steps': [('+', 15)]}]


def solve(start=24, steps=[('+', 13)]):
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


def check(start=24, steps=[('+', 13)]):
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
