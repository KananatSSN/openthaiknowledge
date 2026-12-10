"""ข้อ 16 — 99 − 55 = 44 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 99, 'steps': [('-', 55)]}
ANSWER = 44
VARIANTS = [{'start': 100}, {'steps': [('-', 56)]}, {'start': 94, 'steps': [('-', 52)]}]


def solve(start=99, steps=[('-', 55)]):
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


def check(start=99, steps=[('-', 55)]):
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
