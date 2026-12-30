"""ข้อ 28 — 999a + 93b = 39c + 342d with digits below 7 has only the solution 2116 = 6112₇.

``check`` tests all four-digit numbers; base is the 7."""
PARAMS = {'base': 7}
ANSWER = (2116,)
VARIANTS = [{'base': 8}]


def solve(base=7):
    r = range(base)
    return tuple(1000 * a + 100 * b + 10 * c + d for a in range(1, base) for b in r for c in r for d in r
                 if 1000 * a + 100 * b + 10 * c + d == ((d * base + c) * base + b) * base + a)


def check(base=7):
    out = []
    for n in range(1000, min(10000, base ** 4)):
        m, digits = n, ''
        while m:
            digits += str(m % base)                         # written from the last digit
            m //= base
        if digits == str(n):
            out.append(n)
    return tuple(out)
