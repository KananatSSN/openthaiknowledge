"""ข้อ 22 — (20 × 8) ÷ 4 = 40 pupils.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 20, 'steps': [('*', 8), ('/', 4)]}
ANSWER = 40
VARIANTS = [{'start': 25}, {'steps': [('*', 12), ('/', 6)]}, {'start': 9, 'steps': [('*', 10), ('/', 5)]}]
NOTE = 'The paper prints no answer for this written item; the answer recorded is derived by solve() and confirmed by check().'


def solve(start=20, steps=[('*', 8), ('/', 4)]):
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


def check(start=20, steps=[('*', 8), ('/', 4)]):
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
