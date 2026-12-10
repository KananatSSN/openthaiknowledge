"""ข้อ 3 — 358 + 231 = 589 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 358, 'steps': [('+', 231)]}
ANSWER = 589
VARIANTS = [{'start': 400}, {'steps': [('+', 232)]}, {'start': 66, 'steps': [('+', 34)]}]


def solve(start=358, steps=[('+', 231)]):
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


def check(start=358, steps=[('+', 231)]):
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
