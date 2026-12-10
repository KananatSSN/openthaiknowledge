"""ข้อ 16 — 12 × 89 + 250 = 1,318 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12, 'steps': [('*', 89), ('+', 250)]}
ANSWER = 1318
VARIANTS = [{'start': 15}, {'steps': [('*', 75), ('+', 250)]}, {'start': 6, 'steps': [('*', 120), ('+', 45)]}]


def solve(start=12, steps=[('*', 89), ('+', 250)]):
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


def check(start=12, steps=[('*', 89), ('+', 250)]):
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
