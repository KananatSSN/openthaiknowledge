"""ข้อ 5 — 21 baht at 7 baht a carton buys 3 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 21, 'steps': [('/', 7)]}
ANSWER = 3
VARIANTS = [{'start': 35}, {'steps': [('/', 3)]}, {'start': 54, 'steps': [('/', 6)]}]


def solve(start=21, steps=[('/', 7)]):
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


def check(start=21, steps=[('/', 7)]):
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
