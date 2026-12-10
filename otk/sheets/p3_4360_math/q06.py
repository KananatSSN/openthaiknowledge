"""ข้อ 6 — 39,285 − 29,033 = 10,252 more women (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 39285, 'steps': [('-', 29033)]}
ANSWER = 10252
VARIANTS = [{'start': 40000}, {'steps': [('-', 31250)]}, {'start': 905, 'steps': [('-', 478)]}]


def solve(start=39285, steps=[('-', 29033)]):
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


def check(start=39285, steps=[('-', 29033)]):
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
