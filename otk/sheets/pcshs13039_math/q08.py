"""ข้อ 1.8 — the five cards hold 62 and 89; of the three others from {53, 66, 68, 71, 82}, only 66 + 71 + 82 = 219 makes the total
a multiple of 5.

The answer is the sum of the other three (a tuple if several fit). ``solve`` works mod 5; ``check`` takes the mean of each choice."""

from fractions import Fraction

PARAMS = {'cards': (53, 62, 66, 68, 71, 82, 89), 'known': (62, 89), 'k': 5}
ANSWER = 219
VARIANTS = [{'known': (62, 82)}, {'known': (53, 89)}, {'known': (66, 68)}]
NOTE = "The second drawn card's last digit is smudged; 89 is the reading that gives a choice."


def solve(cards=(53, 62, 66, 68, 71, 82, 89), known=(62, 89), k=5):
    from itertools import combinations
    rest = [c for c in cards if c not in known]
    need = (-sum(known)) % k
    out = sorted({sum(t) for t in combinations(rest, k - len(known)) if sum(t) % k == need})
    return out[0] if len(out) == 1 else tuple(out)


def check(cards=(53, 62, 66, 68, 71, 82, 89), known=(62, 89), k=5):
    from itertools import combinations
    out = set()
    for pick in combinations(cards, k):
        if all(x in pick for x in known) and Fraction(sum(pick), k).denominator == 1:
            out.add(sum(pick) - sum(known))
    out = sorted(out)
    return out[0] if len(out) == 1 else tuple(out)
