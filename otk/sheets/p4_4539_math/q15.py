"""ข้อ 15 — 5 × 1,100 + 6,000 = 11,500 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 5, 'steps': [('*', 1100), ('+', 6000)]}
ANSWER = 11500
VARIANTS = [{'start': 4}, {'steps': [('*', 1250), ('+', 6000)]}, {'start': 3, 'steps': [('*', 800), ('+', 2500)]}]


def solve(start=5, steps=[('*', 1100), ('+', 6000)]):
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


def check(start=5, steps=[('*', 1100), ('+', 6000)]):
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
