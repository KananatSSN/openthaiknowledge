"""ข้อ 8 — 790 − 670 = 120 cm lower (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 790, 'steps': [('-', 670)]}
ANSWER = 120
VARIANTS = [{'start': 820}, {'steps': [('-', 545)]}, {'start': 310, 'steps': [('-', 185)]}]


def solve(start=790, steps=[('-', 670)]):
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


def check(start=790, steps=[('-', 670)]):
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
