"""ข้อ 21 — P(B) = 3/8, P(A ∪ B) = 3/4, P(A ∩ B) = 1/8. ก: 1 − P(A − B) = 1 − 3/8 = 5/8. ข: 1 − P(B − A) = 1 − 1/4 = 3/4. Both are right.

``given`` are P(A), P(B′), P(A′ ∩ B′) and ``claims`` the two values. ``check`` uses 240 equally likely outcomes."""
from fractions import Fraction

PARAMS = {'given': ('1/2', '5/8', '1/4'), 'claims': ('5/8', '3/4')}
ANSWER = 'กข'
VARIANTS = [{'claims': ('3/8', '3/4')}, {'claims': ('5/8', '1/4')}, {'given': ('1/2', '1/2', '1/3'), 'claims': ('2/3', '1/2')}]


def solve(given, claims):
    a, not_b, none = map(Fraction, given)
    facts = (1 - (not_b - none), 1 - (1 - a - none))
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == Fraction(c)) or 'ไม่มี'


def check(given, claims):
    N = 240
    a, not_b, none = (int(N * Fraction(v)) for v in given)
    U = set(range(N))
    A = set(range(a))
    outside = set(range(N - none, N))
    B = {k for k in U - A if k not in outside}
    B |= set(list(A)[:N - not_b - len(B)])
    assert len(B) == N - not_b and len(U - A - B) == none
    facts = (Fraction(len((U - A) | B), N), Fraction(len(A | (U - B)), N))
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == Fraction(c)) or 'ไม่มี'
