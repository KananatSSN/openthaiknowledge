"""ข้อ 11 — 9 boxes × 12 pencils × 7 baht = 756 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 9, 'steps': [('*', 12), ('*', 7)]}
ANSWER = 756
VARIANTS = [{'start': 11}, {'steps': [('*', 12), ('*', 5)]}, {'start': 4, 'steps': [('*', 10), ('*', 6)]}]


def solve(start=9, steps=[('*', 12), ('*', 7)]):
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


def check(start=9, steps=[('*', 12), ('*', 7)]):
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
