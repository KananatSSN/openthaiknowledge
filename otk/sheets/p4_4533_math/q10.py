"""ข้อ 10 — 1,876 kg at 37 baht is 69,412 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1876, 'steps': [('*', 37)]}
ANSWER = 69412
VARIANTS = [{'start': 2045}, {'steps': [('*', 42)]}, {'start': 640, 'steps': [('*', 29)]}]


def solve(start=1876, steps=[('*', 37)]):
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


def check(start=1876, steps=[('*', 37)]):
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
