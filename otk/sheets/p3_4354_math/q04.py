"""ข้อ 4 — 10,650 + 8,360 = 19,010 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 10650, 'steps': [('+', 8360)]}
ANSWER = 19010
VARIANTS = [{'start': 12000}, {'steps': [('+', 7450)]}, {'start': 999, 'steps': [('+', 1001)]}]


def solve(start=10650, steps=[('+', 8360)]):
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


def check(start=10650, steps=[('+', 8360)]):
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
