"""ข้อ 14 — (33 × 15) + 24 = 519 baht (option 1). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 33, 'steps': [('*', 15), ('+', 24)]}
ANSWER = 519
VARIANTS = [{'start': 40}, {'steps': [('*', 12), ('+', 24)]}, {'start': 25, 'steps': [('*', 8), ('+', 15)]}]


def solve(start=33, steps=[('*', 15), ('+', 24)]):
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


def check(start=33, steps=[('*', 15), ('+', 24)]):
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
