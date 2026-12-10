"""ข้อ 18 — 27 − 18 = 9 coconuts at 35 baht is 315 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 27, 'steps': [('-', 18), ('*', 35)]}
ANSWER = 315
VARIANTS = [{'start': 30}, {'steps': [('-', 19), ('*', 35)]}, {'start': 20, 'steps': [('-', 8), ('*', 15)]}]


def solve(start=27, steps=[('-', 18), ('*', 35)]):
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


def check(start=27, steps=[('-', 18), ('*', 35)]):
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
