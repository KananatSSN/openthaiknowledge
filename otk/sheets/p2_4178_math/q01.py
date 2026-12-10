"""ข้อ 1 — 135 + 250 = 385 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 135, 'steps': [('+', 250)]}
ANSWER = 385
VARIANTS = [{'start': 150}, {'steps': [('+', 199)]}, {'start': 48, 'steps': [('+', 52)]}]


def solve(start=135, steps=[('+', 250)]):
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


def check(start=135, steps=[('+', 250)]):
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
