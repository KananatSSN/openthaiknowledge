"""ข้อ 19 — 2,862 ÷ 9 = 318 boxes × 12 baht = 3,816 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2862, 'steps': [('/', 9), ('*', 12)]}
ANSWER = 3816
VARIANTS = [{'start': 2700}, {'steps': [('/', 9), ('*', 15)]}, {'start': 1200, 'steps': [('/', 8), ('*', 20)]}]


def solve(start=2862, steps=[('/', 9), ('*', 12)]):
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


def check(start=2862, steps=[('/', 9), ('*', 12)]):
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
