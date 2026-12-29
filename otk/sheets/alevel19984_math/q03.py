"""ข้อ 3 — At x = −1 the options are −2, 2, −2, 0 and −1, so p(x)q(x) + x² is divisible by x + 1.

The answer lists the divisible options. ``check`` divides sample cubics."""

PARAMS = {'p': 1, 'q': -1}
ANSWER = 'p(x)q(x) + x²'
VARIANTS = [{'q': 1}, {'p': 2}, {'p': -3, 'q': 4}]


def solve(p=1, q=-1):
    value = {'xp(x) + q(x)': -p + q, 'p(x) + xq(x)': p - q, 'p(x)q(x) + x': p * q - 1,
             'p(x)q(x) + x²': p * q + 1, 'p(x) + q(x) + x': p + q - 1}
    return ', '.join(o for o, v in value.items() if v == 0) or 'ไม่มี'


def check(p=1, q=-1):
    def mul(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                out[i + j] += u * v
        return out

    def add(*ps):
        n = max(map(len, ps))
        return [sum(s[i] if i < len(s) else 0 for s in ps) for i in range(n)]

    def divisible(a):                            # synthetic division by x + 1
        carry = 0
        for c in reversed(a):
            carry = c - carry
        return carry == 0
    P, Q = [p - 1, 0, 2, 1], [q + 4, 1, 0, 3]    # constant term first
    assert (P[0] + 2 - 1, Q[0] - 1 - 3) == (p, q)              # values at −1
    x, x2 = [0, 1], [0, 0, 1]
    options = {'xp(x) + q(x)': add(mul(x, P), Q), 'p(x) + xq(x)': add(P, mul(x, Q)),
               'p(x)q(x) + x': add(mul(P, Q), x), 'p(x)q(x) + x²': add(mul(P, Q), x2),
               'p(x) + q(x) + x': add(P, Q, x)}
    return ', '.join(o for o, a in options.items() if divisible(a)) or 'ไม่มี'
