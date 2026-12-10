"""ข้อ 14 — there and back over a 30-m bridge is 60 m (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 30, 'steps': [('*', 2)]}
ANSWER = 60
VARIANTS = [{'start': 45}, {'steps': [('*', 3)]}, {'start': 125, 'steps': [('*', 2)]}]


def solve(start=30, steps=[('*', 2)]):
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


def check(start=30, steps=[('*', 2)]):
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
