"""ข้อ 10 — 68 + 14 = 82 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 68, 'steps': [('+', 14)]}
ANSWER = 82
VARIANTS = [{'start': 70}, {'steps': [('+', 15)]}, {'start': 73, 'steps': [('+', 16)]}]


def solve(start=68, steps=[('+', 14)]):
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


def check(start=68, steps=[('+', 14)]):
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
