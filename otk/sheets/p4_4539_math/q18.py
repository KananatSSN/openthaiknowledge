"""ข้อ 18 — 13,232 + 3 × 13,232 = 4 × 13,232 = 52,928 kg (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 13232, 'steps': [('*', 4)]}
ANSWER = 52928
VARIANTS = [{'start': 12500}, {'steps': [('*', 3)]}, {'start': 2468, 'steps': [('*', 5)]}]


def solve(start=13232, steps=[('*', 4)]):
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


def check(start=13232, steps=[('*', 4)]):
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
