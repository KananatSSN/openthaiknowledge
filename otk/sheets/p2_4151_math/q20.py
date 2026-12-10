"""ข้อ 20 — 45 oranges in piles of 5 is 9 piles at 9 baht: 81 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 45, 'steps': [('/', 5), ('*', 9)]}
ANSWER = 81
VARIANTS = [{'start': 40}, {'steps': [('/', 5), ('*', 7)]}, {'start': 36, 'steps': [('/', 4), ('*', 6)]}]


def solve(start=45, steps=[('/', 5), ('*', 9)]):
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


def check(start=45, steps=[('/', 5), ('*', 9)]):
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
