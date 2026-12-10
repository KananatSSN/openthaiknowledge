"""ข้อ 31 — sec A = √3 csc A gives tan A = √3 (A = 60°) and csc B = 2 (B = 30°): (2 + 1 + 3)/(3 − 4 − 2) = −2.

The answer is the value. ``check`` finds A numerically."""

PARAMS = {'k': 3, 'c1': 1, 'c2': 4}
ANSWER = -2
VARIANTS = [{'c1': 4}, {'c2': 2}, {'c1': 7, 'c2': 10}]
TOL = 1e-6
NOTE = 'Variants change the constants 1 and 4; csc B = √3 csc A holds automatically when A + B = 90°.'


def solve(k=3, c1=1, c2=4):
    # tan A = √k: tan^2 A = k, sec A = √(1 + k); B = 90 - A: cot^2 B = tan^2 A = k, csc B = sec A
    import math
    sec = math.sqrt(1 + k)
    v = (sec + c1 + k) / (k - c2 - sec)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(k=3, c1=1, c2=4):
    import math
    lo, hi = 1e-9, math.pi / 2 - 1e-9
    f = lambda A: 1 / math.cos(A) - math.sqrt(k) / math.sin(A)
    for _ in range(200):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    A = lo
    B = math.pi / 2 - A
    v = (1 / math.cos(A) + c1 + math.tan(A) ** 2) / (1 / math.tan(B) ** 2 - c2 - 1 / math.sin(B))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
