"""ข้อ 18 — 66,660 sticks in bundles of 30 make 2,222 bundles (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 66660, 'steps': [('/', 30)]}
ANSWER = 2222
VARIANTS = [{'start': 72000}, {'steps': [('/', 60)]}, {'start': 6000, 'steps': [('/', 15)]}]


def solve(start=66660, steps=[('/', 30)]):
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


def check(start=66660, steps=[('/', 30)]):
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
