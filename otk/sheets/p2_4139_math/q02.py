"""ข้อ 2 — 18 chopsticks make 9 pairs (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 18, 'steps': [('/', 2)]}
ANSWER = 9
VARIANTS = [{'start': 24}, {'steps': [('/', 1)]}, {'start': 30, 'steps': [('/', 2)]}]


def solve(start=18, steps=[('/', 2)]):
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


def check(start=18, steps=[('/', 2)]):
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
