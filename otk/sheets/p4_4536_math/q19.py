"""ข้อ 19 — 1,200 melons in baskets of 25 fill 48 baskets (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1200, 'steps': [('/', 25)]}
ANSWER = 48
VARIANTS = [{'start': 1500}, {'steps': [('/', 40)]}, {'start': 840, 'steps': [('/', 12)]}]


def solve(start=1200, steps=[('/', 25)]):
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


def check(start=1200, steps=[('/', 25)]):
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
