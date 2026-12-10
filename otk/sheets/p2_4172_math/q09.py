"""ข้อ 9 — 657 + 280 = 937 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 657, 'steps': [('+', 280)]}
ANSWER = 937
VARIANTS = [{'start': 694}, {'steps': [('+', 291)]}, {'start': 757, 'steps': [('+', 271)]}]


def solve(start=657, steps=[('+', 280)]):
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


def check(start=657, steps=[('+', 280)]):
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
