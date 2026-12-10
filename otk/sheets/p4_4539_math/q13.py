"""ข้อ 13 — 216,400 − 131,850 − 19,570 = 64,980 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 216400, 'steps': [('-', 131850), ('-', 19570)]}
ANSWER = 64980
VARIANTS = [{'start': 250000}, {'steps': [('-', 120000), ('-', 19570)]}, {'start': 54321, 'steps': [('-', 12345), ('-', 6789)]}]


def solve(start=216400, steps=[('-', 131850), ('-', 19570)]):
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


def check(start=216400, steps=[('-', 131850), ('-', 19570)]):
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
