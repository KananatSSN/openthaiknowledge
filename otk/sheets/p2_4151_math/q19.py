"""ข้อ 19 — 45 mangosteens in piles of 9 is 5 piles at 10 baht: 50 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 45, 'steps': [('/', 9), ('*', 10)]}
ANSWER = 50
VARIANTS = [{'start': 63}, {'steps': [('/', 9), ('*', 12)]}, {'start': 32, 'steps': [('/', 8), ('*', 5)]}]


def solve(start=45, steps=[('/', 9), ('*', 10)]):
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


def check(start=45, steps=[('/', 9), ('*', 10)]):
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
