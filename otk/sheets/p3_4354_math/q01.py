"""ข้อ 1 — 11,875 + 9,925 = 21,800 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 11875, 'steps': [('+', 9925)]}
ANSWER = 21800
VARIANTS = [{'start': 12500}, {'steps': [('+', 8750)]}, {'start': 345, 'steps': [('+', 678)]}]


def solve(start=11875, steps=[('+', 9925)]):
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


def check(start=11875, steps=[('+', 9925)]):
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
