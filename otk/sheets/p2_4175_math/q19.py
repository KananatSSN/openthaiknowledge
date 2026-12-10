"""ข้อ 19 — 42 cupcakes in boxes of 6 is 7 boxes at 89 baht: 623 baht (option 2); the stem's "ใบ" for the boxes' contents is a printed slip for pieces.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 42, 'steps': [('/', 6), ('*', 89)]}
ANSWER = 623
VARIANTS = [{'start': 48}, {'steps': [('/', 2), ('*', 89)]}, {'start': 36, 'steps': [('/', 4), ('*', 25)]}]


def solve(start=42, steps=[('/', 6), ('*', 89)]):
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


def check(start=42, steps=[('/', 6), ('*', 89)]):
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
