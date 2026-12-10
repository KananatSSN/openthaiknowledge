"""ข้อ 20 — 4,410 books at 45 a cabinet need 98 cabinets (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 4410, 'steps': [('/', 45)]}
ANSWER = 98
VARIANTS = [{'start': 4500}, {'steps': [('/', 35)]}, {'start': 2880, 'steps': [('/', 64)]}]


def solve(start=4410, steps=[('/', 45)]):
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


def check(start=4410, steps=[('/', 45)]):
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
