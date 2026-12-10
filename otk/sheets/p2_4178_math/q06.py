"""ข้อ 6 — 354 bags at 177 a pack need 2 packs (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 354, 'steps': [('/', 177)]}
ANSWER = 2
VARIANTS = [{'start': 531}, {'steps': [('/', 2)]}, {'start': 600, 'steps': [('/', 150)]}]


def solve(start=354, steps=[('/', 177)]):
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


def check(start=354, steps=[('/', 177)]):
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
