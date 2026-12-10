"""ข้อ 7 — 484,606 − 370,804 = 113,802 fewer people (option 2). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 484606, 'steps': [('-', 370804)]}
ANSWER = 113802
VARIANTS = [{'start': 500000}, {'steps': [('-', 299999)]}, {'start': 61204, 'steps': [('-', 45678)]}]


def solve(start=484606, steps=[('-', 370804)]):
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


def check(start=484606, steps=[('-', 370804)]):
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
