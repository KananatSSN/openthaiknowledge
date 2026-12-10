"""ข้อ 16 — 2,668 shirts in boxes of 58 need 46 boxes (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2668, 'steps': [('/', 58)]}
ANSWER = 46
VARIANTS = [{'start': 2900}, {'steps': [('/', 46)]}, {'start': 1080, 'steps': [('/', 24)]}]


def solve(start=2668, steps=[('/', 58)]):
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


def check(start=2668, steps=[('/', 58)]):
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
