"""ข้อ 19 — 5,292 ÷ 7 = 756 cartons a room (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 5292, 'steps': [('/', 7)]}
ANSWER = 756
VARIANTS = [{'start': 5600}, {'steps': [('/', 4)]}, {'start': 2430, 'steps': [('/', 6)]}]


def solve(start=5292, steps=[('/', 7)]):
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


def check(start=5292, steps=[('/', 7)]):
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
