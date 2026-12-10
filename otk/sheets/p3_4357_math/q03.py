"""ข้อ 3 — 6 times 2,590 baht is 15,540 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2590, 'steps': [('*', 6)]}
ANSWER = 15540
VARIANTS = [{'start': 2750}, {'steps': [('*', 4)]}, {'start': 990, 'steps': [('*', 8)]}]


def solve(start=2590, steps=[('*', 6)]):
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


def check(start=2590, steps=[('*', 6)]):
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
