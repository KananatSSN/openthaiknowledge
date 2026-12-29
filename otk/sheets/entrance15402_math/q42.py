"""ข้อ 42 — A ∪ B = S, so P(A) + P(B) − P(A ∩ B) = 1: only 1/3 + 5/6 − 1/6 fits. (The key has 5.)

``check`` finds the probabilities of the three outcomes for each option."""
from fractions import Fraction as F

PARAMS = {'both': F(1, 6)}                      # P(A ∩ B) in option 1
ANSWER = '1'
VARIANTS = [{'both': F(1, 4)}]


def _options(both):
    return (F(1, 3), F(5, 6), both), (F(7, 12), F(5, 6), F(1, 12)), (F(5, 6), F(1, 6), None), (F(1, 3), F(1, 3), F(1, 5))


def solve(both=F(1, 6)):
    ok = []
    for i, (a, b, c) in enumerate(_options(both), 1):
        if (c is None and a + b > 1) or (c is not None and a + b - c == 1):
            ok.append(str(i))
    return ', '.join(ok) or '5'


def check(both=F(1, 6)):
    ok = []
    for i, (a, b, c) in enumerate(_options(both), 1):
        for p2 in (F(k, 120) for k in range(1, 121)):       # the probability of the middle outcome
            p = (a - p2, p2, b - p2)
            if min(p) >= 0 and sum(p) == 1 and c in (None, p2):
                ok.append(str(i))
                break
    return ', '.join(ok) or '5'
