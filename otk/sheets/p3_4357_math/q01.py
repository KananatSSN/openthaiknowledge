"""ข้อ 1 — twice 2,330 baht is 4,660 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2330, 'steps': [('*', 2)]}
ANSWER = 4660
VARIANTS = [{'start': 2450}, {'steps': [('*', 3)]}, {'start': 875, 'steps': [('*', 4)]}]


def solve(start=2330, steps=[('*', 2)]):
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


def check(start=2330, steps=[('*', 2)]):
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
