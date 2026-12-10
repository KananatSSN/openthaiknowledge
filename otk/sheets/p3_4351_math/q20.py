"""ข้อ 20 — 2,784 eggs in baskets of 6 fill 464 baskets (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2784, 'steps': [('/', 6)]}
ANSWER = 464
VARIANTS = [{'start': 3000}, {'steps': [('/', 8)]}, {'start': 1155, 'steps': [('/', 5)]}]


def solve(start=2784, steps=[('/', 6)]):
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


def check(start=2784, steps=[('/', 6)]):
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
