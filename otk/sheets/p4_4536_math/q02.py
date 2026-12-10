"""ข้อ 2 — he had 2,523,000 − 285,000 = 2,238,000 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2523000, 'steps': [('-', 285000)]}
ANSWER = 2238000
VARIANTS = [{'start': 2900000}, {'steps': [('-', 312500)]}, {'start': 45000, 'steps': [('-', 9999)]}]


def solve(start=2523000, steps=[('-', 285000)]):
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


def check(start=2523000, steps=[('-', 285000)]):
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
