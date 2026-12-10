"""ข้อ 3 — the nth fraction is (3n − 2)/(5n − 3): 752 is n = 151 (A = 451) and 66,871 is n = 22,291 (B = 111,452); ห.ร.ม. = 11.

The answer is ห.ร.ม.(A, B). ``check`` walks the pattern term by term."""

PARAMS = {'den': 752, 'num': 66871}
ANSWER = 11
VARIANTS = [{'den': 102}, {'num': 301}, {'den': 47, 'num': 1000}]


def solve(den=752, num=66871):
    import math
    A = 3 * ((den + 3) // 5) - 2
    B = 5 * ((num + 2) // 3) - 3
    assert (den + 3) % 5 == 0 and (num + 2) % 3 == 0
    return math.gcd(A, B)


def check(den=752, num=66871):
    n, p, q, A, B = 1, 1, 2, None, None
    while A is None or B is None:
        if q == den:
            A = p
        if p == num:
            B = q
        n, p, q = n + 1, p + 3, q + 5
    a, b = A, B
    while b:
        a, b = b, a % b
    return a
