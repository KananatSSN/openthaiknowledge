"""ข้อ 28 — both sides of ก are 1 + a + a²; ข fails at (1, 1, 2)-type triples since 1 + a + abc ≠ 1 + c + abc; and
((1 ∗ 2) ∗ 3) ∗ 4 = 41 is prime. ก and ค hold.

a ∗ b = k + ab and ``chain`` holds the numbers of ค. ``check`` tries the integers from −6 to 6."""
from math import isqrt

PARAMS = {'k': 1, 'chain': (1, 2, 3, 4)}
ANSWER = 'กค'
VARIANTS = [{'k': 0}, {'k': 2}, {'chain': (1, 2, 3, 5)}]


def solve(k, chain):
    x = chain[0]
    for y in chain[1:]:
        x = k + x * y
    prime = x > 1 and all(x % d for d in range(2, isqrt(x) + 1))
    return 'ก' + ('ข' if k == 0 else '') + ('ค' if prime else '')      # ∗ is commutative, so ก always holds


def check(k, chain):
    op = lambda a, b: k + a * b
    R = range(-6, 7)
    a_ok = all(op(a, op(1, a)) == op(op(a, 1), a) for a in R)
    b_ok = all(op(a, op(b, c)) == op(op(a, b), c) for a in R for b in R for c in R)
    x = op(op(op(chain[0], chain[1]), chain[2]), chain[3])
    c_ok = sum(x % d == 0 for d in range(1, x + 1)) == 2
    return ''.join(n for n, t in zip('กขค', (a_ok, b_ok, c_ok)) if t)
