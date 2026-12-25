"""ข้อ 27 — the remainder (b − 9)x + 10 − 9a is 1, so b = 9 and a = 1: P(1) + P(9) = 21 + 901 = 922.

``q`` is the 9 of x² + 9. ``check`` divides for whole a and b."""
PARAMS = {'q': 9}
ANSWER = 922
VARIANTS = [{'q': 1}, {'q': 3}, {'q': -9}]


def solve(q):
    a, b = 9 // q, q
    return sum(x ** 3 + a * x * x + b * x + 10 for x in (a, b))


def check(q):
    for a in range(-20, 21):
        for b in range(-20, 21):
            c = [1, a, b, 10]
            for i in (0, 1):                              # long division by x² + q
                c[i + 2] -= c[i] * q
            if c[2:] == [0, 1]:
                return sum(x ** 3 + a * x * x + b * x + 10 for x in (a, b))
    return None
