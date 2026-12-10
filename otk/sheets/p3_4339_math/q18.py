"""ข้อ 18 — 616 fish in baskets of 4 fill 154 baskets (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 616, 'steps': [('/', 4)]}
ANSWER = 154
VARIANTS = [{'start': 720}, {'steps': [('/', 8)]}, {'start': 345, 'steps': [('/', 5)]}]


def solve(start=616, steps=[('/', 4)]):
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


def check(start=616, steps=[('/', 4)]):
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
