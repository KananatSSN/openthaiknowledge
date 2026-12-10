"""ข้อ 8 — 67,800 − 24,900 = 42,900 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 67800, 'steps': [('-', 24900)]}
ANSWER = 42900
VARIANTS = [{'start': 70000}, {'steps': [('-', 31250)]}, {'start': 5200, 'steps': [('-', 2650)]}]


def solve(start=67800, steps=[('-', 24900)]):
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


def check(start=67800, steps=[('-', 24900)]):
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
