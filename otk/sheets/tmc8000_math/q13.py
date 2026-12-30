"""ข้อ 13 — The roots are 1, −1 and −c: their product is −c, and since 1 is a root, a + b + c = −1.

``check`` searches different whole roots for several primes; s is the sign of the product."""
PARAMS = {'s': -1}
ANSWER = -1
VARIANTS = [{'s': 1}]


def solve(s=-1):
    # with x³ + ax² + bx − c the roots are 1, −1, c and a + b − c = −1, so a + b + c = 2c − 1, not one of the options
    return -1 if s < 0 else 'ไม่มี'


def check(s=-1):
    kinds = set()
    for c in (2, 3, 5, 7, 11):
        r = range(-c, c + 1)
        sums = {-(p + q + t) + p * q + q * t + t * p + c for p in r for q in r for t in r if p < q < t and p * q * t == s * c}
        kinds.add(tuple(sorted(k for k, v in ((-1, -1), (0, 0), (1, 1), ('c', c), ('2c', 2 * c)) if sums == {v})))
    assert len(kinds) == 1
    good = kinds.pop()
    return good[0] if good else 'ไม่มี'
