"""ข้อ 2 — 416 + 342 = 758 eggs (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 416, 'steps': [('+', 342)]}
ANSWER = 758
VARIANTS = [{'start': 450}, {'steps': [('+', 343)]}, {'start': 99, 'steps': [('+', 11)]}]


def solve(start=416, steps=[('+', 342)]):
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


def check(start=416, steps=[('+', 342)]):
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
