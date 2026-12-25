"""ข้อ 27 — (a + 1)(b + 1)(c + 1) = 30 = 2·3·5, so the numbers are 1, 2 and 4: 7.

``v`` is the 29. The answer lists the possible sums. ``check`` tries all a, b, c in the printed form."""
PARAMS = {'v': 29}
ANSWER = (7,)
VARIANTS = [{'v': 23}, {'v': 41}, {'v': 7}]


def solve(v):
    n = v + 1
    return tuple(sorted({p + q + n // (p * q) - 3 for p in range(2, n) if n % p == 0
                         for q in range(2, n // p) if n // p % q == 0}))


def check(v):
    return tuple(sorted({a + b + c for a in range(1, v) for b in range(1, v) for c in range(1, v)
                         if a * b * c + a * b + b * c + c * a + a + b + c == v}))
