"""ข้อ 16 — 45 − 3 = 42 trees in rows of 7 make 6 rows (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 45, 'steps': [('-', 3), ('/', 7)]}
ANSWER = 6
VARIANTS = [{'start': 52}, {'steps': [('-', 10), ('/', 7)]}, {'start': 30, 'steps': [('-', 6), ('/', 4)]}]


def solve(start=45, steps=[('-', 3), ('/', 7)]):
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


def check(start=45, steps=[('-', 3), ('/', 7)]):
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
