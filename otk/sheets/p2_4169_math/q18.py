"""ข้อ 18 — ตุ้ม 5 h and ยุ้ย 2 × 5 = 10 h: 15 h together (option 2).

The answer is a + 2a = 3a, entered as start × 3. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 5, 'steps': [('*', 3)]}
ANSWER = 15
VARIANTS = [{'start': 4}, {'steps': [('*', 4)]}, {'start': 7, 'steps': [('*', 3)]}]


def solve(start=5, steps=[('*', 3)]):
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


def check(start=5, steps=[('*', 3)]):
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
