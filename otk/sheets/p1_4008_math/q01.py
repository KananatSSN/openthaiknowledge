"""ข้อ 1 — 25 + 24 = 49 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 25, 'steps': [('+', 24)]}
ANSWER = 49
VARIANTS = [{'start': 27}, {'steps': [('+', 25)]}, {'start': 30, 'steps': [('+', 26)]}]


def solve(start=25, steps=[('+', 24)]):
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


def check(start=25, steps=[('+', 24)]):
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
