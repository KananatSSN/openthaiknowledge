"""ข้อ 28 — 2560 = 2⁹ × 5, so A = 2, C = 9, B = 5: A + B + C = 16, ABC = 90, A(B + C) = 28 but AB − C = 1, not 8 (option 4).

The answer is the false statement. A is read as the prime 2, as the transcript does. ``check`` factors by trial division."""

PARAMS = {'n': 2560}
ANSWER = 4
VARIANTS = [{'n': 1792}, {'n': 162}, {'n': 48}]
NOTE = 'The split 2560 = A^C × B with A prime and B odd, as the transcript reads it.'


def solve(n=2560):
    c, m = 0, n
    while m % 2 == 0:
        m //= 2
        c += 1
    A, B, C = 2, m, c
    sts = [A + B + C != 16, A * B * C != 90, A * (B + C) != 28, A * B - C != 8]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=2560):
    f = {}
    m, p = n, 2
    while m > 1:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1
    A = 2
    C = f[2]
    B = n // 2 ** C
    sts = [A + B + C - 16 != 0, A * B * C - 90 != 0, A * (B + C) - 28 != 0, A * B - C - 8 != 0]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
