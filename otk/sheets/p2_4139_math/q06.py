"""ข้อ 6 — 36 pens make 18 pairs (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 36, 'steps': [('/', 2)]}
ANSWER = 18
VARIANTS = [{'start': 40}, {'steps': [('/', 4)]}, {'start': 22, 'steps': [('/', 2)]}]


def solve(start=36, steps=[('/', 2)]):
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


def check(start=36, steps=[('/', 2)]):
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
