"""ข้อ 38 — 1: 1/3. 2: P(A − B) = 0.2 and P(A ∩ B) = 0.2, so P(A) = 0.4. 3: 3/8 + 3/8. 4: 1/6 is less than 5/6.

``check`` lists the outcomes."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'claim': 6}                           # P(A) = claim/10 in statement 2
ANSWER = '(1), (3)'
VARIANTS = [{'claim': 4}]


def solve(claim=6):
    return '(1), (2), (3)' if claim == 4 else '(1), (3)'


def check(claim=6):
    one = next(F(k, 60) for k in range(61) if F(k, 60) * 3 == 1) == F(1, 3)
    s = {a + ab for a in range(11) for ab in range(11) for b in range(11)       # tenths: A only, both, B only
         if a + ab + b <= 10 and 10 - a == 8 and b == 3 and ab + b == 5}
    c = list(product('HT', repeat=3))
    three = F(sum(p.count('H') == 2 or p.count('T') == 2 for p in c), len(c)) == F(3, 4)
    d = [a == b for a, b in product(range(6), repeat=2)]
    t = (one, s == {claim}, three, sum(d) > len(d) - sum(d))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
