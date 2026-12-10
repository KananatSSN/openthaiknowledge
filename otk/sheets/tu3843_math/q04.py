"""ข้อ 4 — 26 · 52³ · 10⁴ · (6 · 5) = 2¹² · 3 · 5⁵ · 13⁴ (option 4).

The answer is the option. Each option is (exponent of 2, 3, 5, 13). ``check`` multiplies the options out."""

PARAMS = {'letters': 26, 'mid': 3, 'digits': 4, 'syms': 6, 'opts': ((9, 1, 5, 3), (9, 1, 5, 4), (12, 1, 5, 3), (12, 1, 5, 4))}
ANSWER = 4
VARIANTS = [{'mid': 2}, {'digits': 3}, {'syms': 4, 'opts': ((9, 1, 5, 3), (13, 1, 4, 4), (12, 1, 5, 3), (12, 1, 5, 4))}]


def solve(letters=26, mid=3, digits=4, syms=6, opts=((9, 1, 5, 3), (9, 1, 5, 4), (12, 1, 5, 3), (12, 1, 5, 4))):
    n = letters * (2 * letters) ** mid * 10 ** digits * syms * (syms - 1)
    ex = []
    for p in (2, 3, 5, 13):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        ex.append(e)
    assert n == 1
    return opts.index(tuple(ex)) + 1 if tuple(ex) in opts else 0


def check(letters=26, mid=3, digits=4, syms=6, opts=((9, 1, 5, 3), (9, 1, 5, 4), (12, 1, 5, 3), (12, 1, 5, 4))):
    n = 1
    for _ in range(letters):
        pass
    n = letters
    for _ in range(mid):
        n *= 2 * letters
    for _ in range(digits):
        n *= 10
    n *= syms * (syms - 1)
    vals = [2 ** a * 3 ** b * 5 ** c * 13 ** d for a, b, c, d in opts]
    return vals.index(n) + 1 if n in vals else 0
