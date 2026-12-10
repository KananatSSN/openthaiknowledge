"""ข้อ 4 — 72 athletes in groups of 8 make 9 groups (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 72, 'steps': [('/', 8)]}
ANSWER = 9
VARIANTS = [{'start': 64}, {'steps': [('/', 9)]}, {'start': 56, 'steps': [('/', 7)]}]


def solve(start=72, steps=[('/', 8)]):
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


def check(start=72, steps=[('/', 8)]):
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
