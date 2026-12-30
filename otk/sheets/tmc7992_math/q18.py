"""ข้อ 18 — |64x − 20| is 4 or 46, so x is −26/64, 16/64, 24/64, 66/64: one negative number.

``check`` finds the solutions in 64ths; a is the 20. The answer is the number of negative solutions."""
PARAMS = {'a': 20}
ANSWER = 1
VARIANTS = [{'a': 2}]


def solve(a=20):
    return sum(a + d < 0 for d in (-46, -4, 4, 46))


def check(a=20):
    found = [k for k in range(-500, 501) if (25 - abs(k - a)) ** 2 == 441]
    assert len(found) == 4
    return sum(k < 0 for k in found)
